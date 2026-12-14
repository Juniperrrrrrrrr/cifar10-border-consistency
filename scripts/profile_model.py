"""Count Conv/Linear forward MACs, excluding other operations and backward."""
import json,sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parents[1]))
import torch
from src.model import ResNet20

torch.set_num_threads(2)
model=ResNet20().eval();records=[];hooks=[]
def counter(name):
 def hook(module,inputs,output):
  if isinstance(module,torch.nn.Conv2d):
   macs=output.numel()*(module.in_channels//module.groups)*module.kernel_size[0]*module.kernel_size[1]
  else:macs=output.numel()*module.in_features
  records.append({'layer':name,'type':type(module).__name__,'macs_per_image':int(macs)})
 return hook
for name,module in model.named_modules():
 if isinstance(module,(torch.nn.Conv2d,torch.nn.Linear)):hooks.append(module.register_forward_hook(counter(name)))
with torch.no_grad():model(torch.zeros(1,3,32,32))
for hook in hooks:hook.remove()
record={'parameters':sum(p.numel() for p in model.parameters()),'conv_linear_macs_per_image':sum(x['macs_per_image'] for x in records),'definition':'Conv2d and Linear forward multiply-accumulate count; excludes BN, activation, pooling, loss and backward. A MAC is one multiplication plus accumulation. This is an analytical count, not measured device FLOPs.','single_branch_transformed_images_per_run':540000,'paired_transformed_images_per_run':1080000,'layers':records}
Path('research/model_compute.json').write_text(json.dumps(record,indent=2)+'\n')
print('Parameters:',record['parameters'],'Conv/Linear MACs per image:',record['conv_linear_macs_per_image'])
