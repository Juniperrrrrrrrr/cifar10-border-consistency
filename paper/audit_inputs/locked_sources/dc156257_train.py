"""Paired reproducible training. No test-set reads occur in this entry point."""
import argparse
import csv
import hashlib
import json
import os
import platform
import random
import subprocess
import time
from pathlib import Path
import numpy as np
import torch
from torch import nn
from .data import load_train
from .model import ResNet20
from .transforms import paired_views, shift_batch, normalize, SHIFTS
from .losses import pair_loss


def digest_model(model):
    h=hashlib.sha256()
    for k,v in model.state_dict().items():
        h.update(k.encode()); h.update(v.cpu().numpy().tobytes())
    return h.hexdigest()


def augmentation(seed,epoch,indices):
    rng=np.random.default_rng(np.random.SeedSequence([seed,epoch,2026]))
    order=rng.permutation(indices)
    # Draw arrays for every original ID so the meaning is independent of batching.
    flips=rng.random(50000)<.5
    shifts=np.asarray(SHIFTS,dtype=np.int64)[rng.integers(0,80,50000)]
    h=hashlib.sha256(order.tobytes()+flips.tobytes()+shifts.tobytes()).hexdigest()
    return order,flips,shifts,h


def synchronize(device):
    if device.type=='mps':torch.mps.synchronize()
    elif device.type=='cuda':torch.cuda.synchronize()


def train(config):
    seed=int(config['seed']);group=config['group']
    run_id=config.get('run_id',f'{group.lower()}-s{seed}')
    folder=Path('runs')/run_id
    folder.mkdir(parents=True,exist_ok=False)
    (folder/'config.json').write_text(json.dumps(config,indent=2)+'\n')
    random.seed(seed);np.random.seed(seed);torch.manual_seed(seed)
    torch.set_num_threads(config.get('cpu_threads',4))
    device=torch.device(config.get('device','mps'))
    if device.type=='mps' and not torch.backends.mps.is_available():
        raise RuntimeError('MPS unavailable; run in authorized host environment, do not silently change device')
    arrays,labels,indices,stats=load_train(config.get('data_root','data'))
    # uint8 host dataset; float32 full train image tensor on the already authorized device.
    images=torch.from_numpy(arrays.copy()).permute(0,3,1,2).to(device=device,dtype=torch.float32)/255
    targets=torch.from_numpy(labels).to(device)
    model=ResNet20()
    initial_hash=digest_model(model)
    model.to(device)
    optimizer=torch.optim.SGD(model.parameters(),lr=config.get('lr',.1),momentum=.9,weight_decay=.0005)
    epochs=config['epochs']
    scheduler=torch.optim.lr_scheduler.CosineAnnealingLR(optimizer,T_max=epochs)
    mean=stats['mean'];std=stats['std']
    batch_size=config.get('batch_size',128)
    coefficient=1.0 if group=='Pair-JS' else 0.0
    try:commit=subprocess.check_output(['git','rev-parse','HEAD'],text=True).strip()
    except subprocess.CalledProcessError:commit='uncommitted'
    metadata={'run_id':run_id,'group':group,'seed':seed,'config':config,
      'initialization_sha256':initial_hash,'code_commit':commit,
      'device':str(device),'torch':torch.__version__,'platform':platform.platform(),
      'normalization':stats,'peak_memory_bytes':0,
      'memory_measurement':'maximum observed torch MPS allocated bytes sampled after forward and backward; not a hardware peak' if device.type=='mps' else 'allocator peak',
      'epochs':epochs,'augmentation_hashes_path':str(folder/'augmentations.json'),
      'status':'running','original_images_processed':0,'transformed_images_processed':0}
    (folder/'metadata.json').write_text(json.dumps(metadata,indent=2)+'\n')
    augmentation_rows=[];epoch_rows=[]
    synchronize(device);start=time.perf_counter()
    try:
        for epoch in range(epochs):
            synchronize(device);epstart=time.perf_counter()
            order,flips,shifts,aug_hash=augmentation(seed,epoch,indices)
            augmentation_rows.append({'epoch':epoch+1,'sha256':aug_hash})
            running=torch.zeros(3,device=device);n=0;steps=0
            model.train()
            for offset in range(0,len(order),batch_size):
                ids=order[offset:offset+batch_size]
                ids_t=torch.as_tensor(ids,device=device)
                x=images[ids_t];y=targets[ids_t]
                flip=torch.as_tensor(flips[ids],device=device)
                dx=torch.as_tensor(shifts[ids,0],device=device);dy=torch.as_tensor(shifts[ids,1],device=device)
                optimizer.zero_grad(set_to_none=True)
                if group in ('Pair-CE','Pair-JS'):
                    b,r=paired_views(x,flip,dx,dy)
                    logits=model(normalize(torch.cat([b,r],0),mean,std))
                    loss,ce,js=pair_loss(logits[:len(ids)],logits[len(ids):],y,coefficient)
                    multiplier=2
                else:
                    x=torch.where(flip[:,None,None,None],x.flip(-1),x)
                    transformed=shift_batch(x,dx,dy,'B' if group=='Black' else 'R')
                    logits=model(normalize(transformed,mean,std))
                    ce=nn.functional.cross_entropy(logits,y);js=torch.zeros((),device=device);loss=ce;multiplier=1
                if device.type=='mps':metadata['peak_memory_bytes']=max(metadata['peak_memory_bytes'],torch.mps.current_allocated_memory())
                loss.backward()
                if device.type=='mps':metadata['peak_memory_bytes']=max(metadata['peak_memory_bytes'],torch.mps.current_allocated_memory())
                optimizer.step()
                running+=torch.stack([loss.detach(),ce.detach(),js.detach()])*len(ids)
                n+=len(ids);steps+=1
                metadata['original_images_processed']+=len(ids)
                metadata['transformed_images_processed']+=len(ids)*multiplier
                if config.get('max_steps') and steps>=config['max_steps']:break
            synchronize(device)
            values=(running/n).cpu().tolist()
            if not np.all(np.isfinite(values)):raise FloatingPointError(f'non-finite loss: {values}')
            row={'epoch':epoch+1,'loss':values[0],'ce':values[1],'js':values[2],
                 'lr':optimizer.param_groups[0]['lr'],'seconds':time.perf_counter()-epstart,
                 'original_images':n,'augmentation_sha256':aug_hash}
            epoch_rows.append(row)
            with (folder/'epochs.csv').open('w',newline='') as f:
                writer=csv.DictWriter(f,fieldnames=list(row));writer.writeheader();writer.writerows(epoch_rows)
            (folder/'augmentations.json').write_text(json.dumps(augmentation_rows,indent=2)+'\n')
            scheduler.step()
            # Save full state every epoch, always final-epoch selection; resume is explicit.
            checkpoint={'model':model.state_dict(),'optimizer':optimizer.state_dict(),
               'scheduler':scheduler.state_dict(),'epoch':epoch+1,'config':config,'mean':mean,'std':std,
               'seed':seed,'group':group,'initialization_sha256':initial_hash,'code_commit':commit}
            torch.save(checkpoint,folder/'last.pt.tmp');os.replace(folder/'last.pt.tmp',folder/'last.pt')
            print(json.dumps({'run_id':run_id,**row}),flush=True)
        metadata['status']='completed'
    except BaseException as error:
        metadata['status']='failed';metadata['error']=repr(error);raise
    finally:
        synchronize(device)
        metadata['training_seconds']=time.perf_counter()-start
        metadata['epochs_completed']=len(epoch_rows)
        metadata['epoch_seconds']=[r['seconds'] for r in epoch_rows]
        metadata['final_model_sha256']=digest_model(model)
        (folder/'metadata.json').write_text(json.dumps(metadata,indent=2)+'\n')
    return metadata


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--config',required=True)
    args=parser.parse_args();train(json.loads(Path(args.config).read_text()))
