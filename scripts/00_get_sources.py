"""Download the exact publisher archives if absent; verify every archive with publisher MD5."""
from pathlib import Path
import os,hashlib,urllib.request,time
ROOT=Path(__file__).resolve().parents[1]
DIR=Path(os.environ.get('BUAN_DATA_DIR',ROOT/'data'/'raw'))
DIR.mkdir(parents=True,exist_ok=True)
archives={
 'additional.zip':'88626a90c7f4bdf0cfdb6c39a2c2fd31',
 'musicoset_popularity.zip':'f14c16252f1cb3af49f5f8fad56deaaa',
}
def checksum(p):
 h=hashlib.md5()
 with open(p,'rb') as f:
  for part in iter(lambda:f.read(2**22),b''):h.update(part)
 return h.hexdigest()
inventory=[]
for name,digest in archives.items():
 env_name='BUAN_EXPANDED_ZIP' if name=='additional.zip' else 'BUAN_WEEKLY_ZIP'
 p=Path(os.environ.get(env_name,DIR/name))
 if not p.exists():
  url=f'https://zenodo.org/records/4904639/files/{name}?download=1'
  for attempt in range(3):
   try:
    print('Fetching',name,flush=True)
    urllib.request.urlretrieve(url,str(p)+'.part')
    Path(str(p)+'.part').replace(p)
    break
   except Exception as exc:
    if attempt==2:raise RuntimeError(f'Unable to download {name} from publisher: {exc}')
    time.sleep(3*(attempt+1))
 result=checksum(p)
 if result!=digest:raise RuntimeError(f'Publisher source checksum mismatch: {name} {result} != {digest}')
 print('Verified publisher source',p.name,result,flush=True)

 import zipfile,csv,io
 with zipfile.ZipFile(p) as z:
  for key in z.namelist():
   if Path(key).name not in ['hits_dataset.csv','nonhits_dataset.csv','artist_chart.csv','song_chart.csv']:continue
   with z.open(key) as raw:
    rows=csv.reader(io.TextIOWrapper(raw,encoding='utf-8'),delimiter='\t')
    cols=len(next(rows));count=sum(1 for row in rows)
   inventory.append([name,key,z.getinfo(key).file_size,count,cols])
out=ROOT/'outputs/tables/input_inventory.csv'
out.parent.mkdir(parents=True,exist_ok=True)
with out.open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['archive','member','bytes','rows','columns']);w.writerows(inventory)
