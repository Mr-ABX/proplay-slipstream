from pathlib import Path
import hashlib, json, shutil, ssl, urllib.request

base = Path(__file__).resolve().parent
ctx = ssl.create_default_context(cafile='/etc/ssl/cert.pem')
assets = {
 'mercedes': 'https://upload.wikimedia.org/wikipedia/commons/b/b9/Mercedes-Benz_free_logo.svg',
 'mclaren': 'https://upload.wikimedia.org/wikipedia/commons/c/cb/McLaren_Speedmark.svg',
 'ferrari': 'https://media.formula1.com/image/upload/common/f1/2025/ferrari/2025ferrarilogolight.svg',
 'redbull': 'https://media.formula1.com/image/upload/common/f1/2025/redbullracing/2025redbullracinglogowhite.svg',
}
name = 'Mercedes-Benz_free_logo.svg'
digest = hashlib.md5(name.encode()).hexdigest()
assets['mercedes'] = f'https://upload.wikimedia.org/wikipedia/commons/{digest[0]}/{digest[:2]}/{name}'
results = []
for key, url in assets.items():
 try:
  req = urllib.request.Request(url, headers={'User-Agent':'ProPlayDesignResearch/1.0'})
  with urllib.request.urlopen(req,context=ctx,timeout=30) as r:
   data = r.read(); content_type = r.headers.get('Content-Type')
  path = base/'assets/logos'/f'{key}.svg'
  path.write_bytes(data)
  results.append({'key':key,'url':url,'path':str(path),'contentType':content_type,'bytes':len(data)})
 except Exception as e:
  results.append({'key':key,'url':url,'error':str(e)})
for key, raw in [('hamilton','Im3'),('verstappen','Im4'),('russell','Im6'),('antonelli','Im7')]:
 shutil.copyfile(base/'assets/source'/f'{raw}.png',base/'assets/helmets'/f'{key}-2025.png')
(base/'download-manifest.json').write_text(json.dumps(results,indent=2)+'\n')
print(json.dumps(results,indent=2))
