"""Optional: run with Python 3 on a computer that can reach Pexels/Pixabay.
Downloads media into assets/ and embeds the same 1600px photos in the preview.
The original remote URLs and license sources remain in photo-manifest.json.
"""
from pathlib import Path
from urllib.request import Request,urlopen
from concurrent.futures import ThreadPoolExecutor
import base64,json,subprocess,sys
D=Path(__file__).resolve().parent
p=D/'media.json'; media=json.loads(p.read_text()); (D/'assets').mkdir(exist_ok=True)
def download(m):
 if m['url'].startswith('data:'):return m
 try:
  req=Request(m['url'],headers={'User-Agent':'Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/130.0 Safari/537.36'})
  with urlopen(req,timeout=25) as r:
   ct=r.headers.get_content_type(); data=r.read(15_000_001)
  if not ct.startswith('image/') or len(data)>15_000_000:raise ValueError('Invalid or oversized image')
  suffix={'image/jpeg':'jpg','image/png':'png','image/webp':'webp'}.get(ct,'img'); (D/'assets'/(m['key']+'.'+suffix)).write_bytes(data)
  m['url']='data:'+ct+';base64,'+base64.b64encode(data).decode();print('OK:',m['key'])
 except Exception as e:print('Remote image retained:',m['key'],e)
 return m
with ThreadPoolExecutor(max_workers=4) as ex: media=list(ex.map(download,media))
p.write_text(json.dumps(media,ensure_ascii=False,indent=2));subprocess.run([sys.executable,str(D/'package.py')],check=True);print('Updated index.html and standalone preview.')
