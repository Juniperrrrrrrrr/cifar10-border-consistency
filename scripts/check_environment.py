import json,platform,shutil,sys,torch,torchvision,numpy
print(json.dumps({'python':sys.version,'platform':platform.platform(),
 'torch':torch.__version__,'torchvision':torchvision.__version__,'numpy':numpy.__version__,
 'mps_built':torch.backends.mps.is_built(),'mps_available':torch.backends.mps.is_available(),
 'cuda':torch.cuda.is_available(),'disk_free_bytes':shutil.disk_usage('.').free,
 'git':shutil.which('git'),'latexmk':shutil.which('latexmk')},indent=2))
