from pathlib import Path
import json,html,re,shutil,io,zipfile
from PIL import Image,ImageDraw
from pypdf import PdfReader,PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4

root=Path(__file__).resolve().parent
state=json.loads((root/'figma-state.json').read_text())
formats={'p':('portrait','1080 × 1350',1350),'s':('square','1080 × 1080',1080),'v':('vertical','1080 × 1920',1920)}
def cover(title,subtitle):
 b=io.BytesIO();c=canvas.Canvas(b,pagesize=A4);W,H=A4
 c.setFillColor(HexColor('#080A0E'));c.rect(0,0,W,H,fill=1,stroke=0)
 c.setFillColor(HexColor('#FB010B'));c.rect(40,H-80,60,4,fill=1,stroke=0)
 c.setFillColor(HexColor('#F4F5F7'));c.setFont('Helvetica-Bold',28);c.drawString(40,H-132,'Slipstream / Social kit')
 c.setFont('Helvetica-Bold',21);c.drawString(40,H-176,title)
 c.setFillColor(HexColor('#A7AFBC'));c.setFont('Helvetica',11)
 lines=[subtitle,'24 October 2026 · ProPlay · Figma review masters','','Manrope / Inter / #FB010B','Eight reusable template families, three authoring sizes.','','Native text, diagrams and shapes. Photos remain raster.','The product screen is a design preview, not a released-feature claim.','','These are editable samples, not a scheduled posting queue.','Refresh dates, timezone, sources and asset permissions before publishing.','Native Instagram/WhatsApp crop previews remain required.','','Research notes record blocked Instagram feed/specification access.','Working crop guides are our recommendations, not official safe zones.','','Use caption-pack.md and content-workflow.md for platform-specific reuse.']
 y=H-220
 for line in lines:c.drawString(40,y,line);y-=24
 c.save();b.seek(0);return PdfReader(b)

manifest=[]
for m in state['masterComponents']:
 fmt,size,H=formats[m['format']];num=int(m['key'][1:]);slug=re.sub('[^a-z0-9]+','-',m['family'].lower()).strip('-')
 img=root/'previews'/f"{m['nodeId'].replace(':','-')}.png";pdf=root/'exports'/f"{m['key']}.pdf"
 assert img.is_file() and pdf.is_file(),m['key']
 with Image.open(img) as im:assert im.size==(1080,H),(m['key'],im.size)
 dst=root/'exports/png'/fmt/f'{num:02}-{slug}.png';dst.parent.mkdir(parents=True,exist_ok=True);shutil.copy2(img,dst)
 manifest.append({'key':m['key'],'title':m['family'],'format':fmt,'size':size,'nodeId':m['nodeId'],'image':str(img.relative_to(root)),'png':str(dst.relative_to(root)),'pdf':str(pdf.relative_to(root))})
(root/'review-manifest.json').write_text(json.dumps(manifest,indent=2))
for key,(fmt,size,H) in formats.items():
 writer=PdfWriter();writer.append(cover(fmt.capitalize()+' templates',size+' · Eight native Figma vector exports'))
 for item in manifest:
  if item['format']==fmt:writer.append(str(root/item['pdf']))
 with (root/f'Slipstream-Social-Kit-{fmt.title()}.pdf').open('wb') as f:writer.write(f)
 # Contact sheet for a fast visual review of all eight masters.
 cellW,cellH=(296,432) if key=='p' else (296,366) if key=='s' else (296,556)
 out=Image.new('RGB',(cellW*4+20,cellH*2+20),'#20242C');d=ImageDraw.Draw(out)
 items=[i for i in manifest if i['format']==fmt]
 for n,item in enumerate(items):
  im=Image.open(root/item['image']).convert('RGB');im.thumbnail((270,cellH-56));x=20+(n%4)*cellW;y=20+(n//4)*cellH
  d.text((x,y),f"{n+1:02} / {item['title']}",fill='#F4F5F7');out.paste(im,(x,y+28))
 out.save(root/'previews'/f'{fmt}-overview.png')

writer=PdfWriter();writer.append(cover('Research & how to use','Format choices, edit workflow and publication checks'))
for key in ['research-and-formats','how-to-use']:writer.append(str(root/'exports'/f'{key}.pdf'))
with (root/'Slipstream-Social-Kit-Guide.pdf').open('wb') as f:writer.write(f)

buttons='<button class="active" data-format="portrait">Portrait / 4:5</button><button data-format="square">Square / WhatsApp</button><button data-format="vertical">Story & Reel covers</button>'
cards=''.join(f'<article data-format="{i["format"]}"'+(' hidden' if i['format']!='portrait' else '')+f'><h2>{int(i["key"][1:]):02} / {html.escape(i["title"])}</h2><a href="{i["png"]}" target="_blank"><img src="{i["image"]}" loading="lazy" alt="Slipstream {html.escape(i["title"])} {i["format"]} template"></a><p>{i["size"]} · Native Figma component {i["nodeId"]}</p><footer><a href="{i["png"]}" download>PNG ↧</a><a href="{i["pdf"]}">Vector PDF ↗</a></footer></article>' for i in manifest)
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Slipstream · Social kit</title><style>*{box-sizing:border-box}body{margin:0;background:#080a0e;color:#f4f5f7;font-family:Inter,system-ui,sans-serif}header,main{max-width:1560px;margin:auto;padding:32px}header{border-bottom:1px solid #2b3039}h1{font-size:34px;letter-spacing:-1px;margin:12px 0}header p{max-width:850px;color:#a7afbc;line-height:1.6}.eyebrow{font-size:12px;letter-spacing:2px;color:#a7afbc}.eyebrow:before{content:'';display:inline-block;width:28px;height:3px;background:#fb010b;margin:0 12px 3px 0}a{color:inherit;text-underline-offset:4px}.links,nav{display:flex;flex-wrap:wrap;gap:12px 22px;margin:22px 0}button{background:#111419;color:#f4f5f7;border:1px solid #2b3039;border-radius:10px;padding:12px 18px;cursor:pointer}button.active{border-color:#fb010b;background:#311017}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(290px,1fr));gap:24px}article{padding:16px;background:#111419;border:1px solid #2b3039;border-radius:16px;min-width:0}article h2{font-size:16px;min-height:38px;margin:0 0 16px}article img{width:100%;height:520px;object-fit:contain;object-position:top;background:#080a0e;border-radius:8px;display:block}article p{font-size:12px;color:#a7afbc;line-height:1.6}footer{display:flex;justify-content:space-between;gap:16px;font-size:13px}[hidden]{display:none!important}</style><header><div class="eyebrow">PROPLAY / SLIPSTREAM / STEP 6</div><h1>The social kit.</h1><p>Eight reusable families, three formats. Native editable Figma masters with linked branding, text styles and content fields. Photo and app-preview fills remain raster. Refresh dated examples and approve assets before posting.</p><div class="links"><a href="Slipstream-Social-Kit-Portrait.pdf">Portrait PDF</a><a href="Slipstream-Social-Kit-Square.pdf">Square PDF</a><a href="Slipstream-Social-Kit-Vertical.pdf">Vertical PDF</a><a href="Slipstream-Social-Kit-Guide.pdf">Quick guide</a><a href="caption-pack.md">Captions</a><a href="Slipstream-Social-Kit-Review-Exports.zip">All exports ZIP</a></div><nav>'''+buttons+'''</nav></header><main>'''+cards+'''</main><script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>{document.querySelectorAll('button').forEach(x=>x.classList.toggle('active',x===b));document.querySelectorAll('article').forEach(x=>x.hidden=x.dataset.format!==b.dataset.format)})</script></html>'''
(root/'review-gallery.html').write_text(page)
with zipfile.ZipFile(root/'Slipstream-Social-Kit-Review-Exports.zip','w',zipfile.ZIP_DEFLATED) as z:
 for item in manifest:
  for key in ['png','pdf']:z.write(root/item[key],item[key])
 for name in ['README.md','caption-pack.md','caption-pack.json','content-workflow.md','asset-credits.md','component-api.json','figma-state.json']:
  z.write(root/name,name)
 for p in (root/'research').iterdir():
  if p.is_file():z.write(p,str(p.relative_to(root)))
print(json.dumps({'templates':len(manifest),'pngDimensions':'all correct','formatPDFs':3,'guidePDF':1,'zip':'ready'}))
