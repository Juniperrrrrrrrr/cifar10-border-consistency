"""Training-only split creation; importing this module never loads the test set."""
import argparse
import csv
import hashlib
import json
from pathlib import Path
import numpy as np
from torchvision.datasets import CIFAR10


def prepare(root='data', download=False):
    root = Path(root)
    dataset = CIFAR10(str(root), train=True, download=download)
    labels = np.asarray(dataset.targets, dtype=np.int64)
    rng = np.random.default_rng(2026)
    val = np.sort(np.concatenate([rng.permutation(np.flatnonzero(labels == c))[:500] for c in range(10)]))
    train = np.setdiff1d(np.arange(50000), val)
    np.savez(root/'split.npz', train_indices=train, val_indices=val)
    # Accumulate moments in chunks to avoid materializing a multi-GB float64 array.
    total = np.zeros(3, dtype=np.float64)
    squares = np.zeros(3, dtype=np.float64)
    count = 0
    for ids in np.array_split(train, 90):
        a = dataset.data[ids].astype(np.float64)/255.0
        total += a.sum(axis=(0,1,2)); squares += (a*a).sum(axis=(0,1,2))
        count += len(ids)*32*32
    mean = total/count
    std = np.sqrt(squares/count-mean**2)
    val_set = set(val.tolist())
    manifest = root/'split_manifest.csv'
    with manifest.open('w',newline='') as f:
        writer=csv.writer(f); writer.writerow(['original_index','label','split','sha256'])
        for i in range(50000):
            digest=hashlib.sha256(dataset.data[i].tobytes()+bytes([int(labels[i])])).hexdigest()
            writer.writerow([i,labels[i],'validation' if i in val_set else 'train',digest])
    info={'seed':2026,'train_count':len(train),'validation_count':len(val),
          'mean':mean.tolist(),'std':std.tolist(),'population_statistics':True,
          'manifest_sha256':hashlib.sha256(manifest.read_bytes()).hexdigest(),
          'split_sha256':hashlib.sha256((root/'split.npz').read_bytes()).hexdigest(),
          'test_loaded':False}
    (root/'statistics.json').write_text(json.dumps(info,indent=2)+'\n')
    print(json.dumps(info,indent=2))
    return info


def load_train(root='data'):
    dataset=CIFAR10(root,train=True,download=False)
    indices=np.load(Path(root)/'split.npz')['train_indices']
    statistics=json.loads((Path(root)/'statistics.json').read_text())
    return dataset.data, np.asarray(dataset.targets,dtype=np.int64),indices,statistics


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--root',default='data');parser.add_argument('--download',action='store_true')
    args=parser.parse_args();prepare(args.root,args.download)
