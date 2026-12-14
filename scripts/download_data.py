"""Resumable concurrent official CIFAR archive download, validated before extraction."""
import concurrent.futures,hashlib,os,time,urllib.request
from pathlib import Path
from torchvision.datasets import CIFAR10
from torchvision.datasets.utils import extract_archive
ROOT=Path('data');ROOT.mkdir(exist_ok=True)
URL=CIFAR10.url
SIZE=170498071
BLOCK=8*1024*1024
PARTS=ROOT/'download_parts';PARTS.mkdir(exist_ok=True)

def fetch(pair):
 start,end=pair
 target=PARTS/f'{start}-{end}.part'
 if target.exists() and target.stat().st_size==end-start+1:return target
 for attempt in range(3):
  try:
   done=target.stat().st_size if target.exists() else 0
   request=urllib.request.Request(URL,headers={'Range':f'bytes={start+done}-{end}'})
   with urllib.request.urlopen(request,timeout=25) as response:
    expected=f'bytes {start+done}-{end}/{SIZE}'
    if response.status!=206 or response.headers.get('Content-Range')!=expected:
     raise RuntimeError(f'Invalid range: {response.status} {response.headers.get("Content-Range")}')
    with target.open('ab') as output:
     while chunk:=response.read(256*1024):output.write(chunk)
   if target.stat().st_size!=end-start+1:raise RuntimeError('Truncated range')
   print('Completed range',start,end,flush=True);return target
  except Exception as error:
   print('Retry range',start,attempt,repr(error),flush=True)
   if attempt==2:raise
   time.sleep(2)

if __name__=='__main__':
 ranges=[(start,min(SIZE-1,start+BLOCK-1)) for start in range(0,SIZE,BLOCK)]
 with concurrent.futures.ThreadPoolExecutor(max_workers=8) as pool:
  parts=list(pool.map(fetch,ranges))
 archive=ROOT/'verified-cifar-10-python.tar.gz'
 with archive.open('wb') as out:
  for part in parts:
   with part.open('rb') as inp:
    while block:=inp.read(1024*1024):out.write(block)
 assert hashlib.md5(archive.read_bytes()).hexdigest()==CIFAR10.tgz_md5,'Official archive checksum mismatch'
 extract_archive(str(archive),str(ROOT))
 print('Official archive MD5 verified and extracted. Test pickle not loaded.',flush=True)
