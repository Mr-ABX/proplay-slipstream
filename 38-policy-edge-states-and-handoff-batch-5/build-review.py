from pathlib import Path
import json, html, io
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.colors import HexColor
from reportlab.lib.pagesizes import A4

root=Path(__file__).resolve().parent
state=json.loads((root/'figma-state.json').read_text())
groups={
 'map':('Circuit map update',['cota-map','upcoming-race-map-update']),
 'policies':('Policies & sources',['privacy','terms','credits','assetCredits','about','dataCredits']),
 'recovery':('Recovery states',['offline','newsError','raceMissing','readerMissing','wallpaperMissing','notificationDenied','feedbackError']),
 'sheets':('Review handoff sheets',['privacySheet','deviceSheet','ossSheet','photoSourcesSheet']),
 'handoff':('Handoff boards',['handoffBoard','statesBoard'])}
lookup={f['key']:f for f in state['exportFrames']}
titles={'cota-map':'Circuit of the Americas · map preview','upcoming-race-map-update':'US race weekend · updated map','privacy':'Privacy policy','terms':'Terms of use','credits':'Credits & rights','assetCredits':'Images & identities','about':'About Slipstream','dataCredits':'Data & sources','offline':'Offline News','newsError':'Feed load failed','raceMissing':'Race data unavailable','readerMissing':'Story unavailable','wallpaperMissing':'Wallpaper preview failed','notificationDenied':'Notifications blocked','feedbackError':'Feedback failed · retained draft','privacySheet':'Privacy choices · review handoff','deviceSheet':'Device settings · review handoff','ossSheet':'Software & fonts · inventory pending','photoSourcesSheet':'Photo source index','handoffBoard':'Click-through handoff','statesBoard':'Reusable state patterns'}
manifest=[]
for group,(label,keys) in groups.items():
 for key in keys:
  f=lookup[key]; png=f"previews/{f['id'].replace(':','-')}.png"; pdf=f'exports/{key}.pdf'
  assert (root/png).is_file(),png
  assert (root/pdf).is_file(),pdf
  manifest.append({'key':key,'nodeId':f['id'],'group':group,'title':titles[key],'image':png,'pdf':pdf})
(root/'review-manifest.json').write_text(json.dumps(manifest,indent=2))

cover=io.BytesIO(); c=canvas.Canvas(cover,pagesize=A4); W,H=A4
c.setFillColor(HexColor('#080A0E'));c.rect(0,0,W,H,fill=1,stroke=0)
c.setFillColor(HexColor('#FB010B'));c.rect(40,H-78,46,4,fill=1,stroke=0)
c.setFillColor(HexColor('#F4F5F7'));c.setFont('Helvetica-Bold',28);c.drawString(40,H-128,'Slipstream')
c.setFont('Helvetica-Bold',21);c.drawString(40,H-166,'Step 5 / Design review')
c.setFillColor(HexColor('#A7AFBC'));c.setFont('Helvetica',11);c.drawString(40,H-198,'23 October 2026 · ProPlay · Team file')
lines=[
 'COTA map preview added to the race-weekend screen.',
 'Six policy/source views, seven recovery examples, four review sheets.',
 '119 control reactions inspected structurally; no invalid destinations.',
 '',
 'Review drafts, not approved legal policies or working software.',
 'Operator details, SDK/data practices and rights need confirmation.',
 'No device permissions, consent, feedback or downloads are changed.',
 '',
 'Next: social templates. Extra profile tabs remain deferred.',
 'Use PLAN-STATUS.md for the complete checklist.',
 'Open review-gallery.html for full-size images and native PDFs.',
 '',
 'Map attribution: © OpenStreetMap contributors · ODbL 1.0',
 'https://www.openstreetmap.org/copyright',
]
y=H-250
for line in lines:
 c.drawString(40,y,line);y-=24
c.setFont('Helvetica',9);c.drawString(40,44,'Native Figma exports follow; text and vector geometry are preserved.')
c.save();cover.seek(0)
writer=PdfWriter();writer.append(PdfReader(cover))
for item in manifest: writer.append(str(root/item['pdf']))
with (root/'Slipstream-Step-5-Review.pdf').open('wb') as f:writer.write(f)

buttons='<button data-filter="all" class="active">All</button>'+''.join(f'<button data-filter="{k}">{html.escape(v[0])}</button>' for k,v in groups.items())
cards=''.join(f'<article data-group="{i["group"]}"><h2>{html.escape(i["title"])}</h2><a href="{i["image"]}" target="_blank"><img loading="lazy" src="{i["image"]}" alt="{html.escape(i["title"])}"></a><footer><span>Figma {i["nodeId"]}</span><a href="{i["pdf"]}">Native PDF ↗</a></footer></article>' for i in manifest)
page='''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Slipstream · Step 5 review</title><style>
*{box-sizing:border-box}body{margin:0;background:#080a0e;color:#f4f5f7;font-family:Inter,system-ui,sans-serif}header,main{max-width:1540px;margin:auto;padding:32px}header{border-bottom:1px solid #2b3039}h1{font-size:32px;letter-spacing:-1px;margin:12px 0}p{color:#a7afbc;max-width:850px;line-height:1.6}a{color:#f4f5f7;text-underline-offset:4px}.eyebrow{font-size:12px;letter-spacing:2px;color:#a7afbc}.eyebrow:before{content:'';display:inline-block;width:26px;height:3px;background:#fb010b;margin:0 12px 3px 0}nav{display:flex;gap:8px;flex-wrap:wrap;margin-top:24px}button{background:#111419;color:#f4f5f7;border:1px solid #2b3039;border-radius:10px;padding:12px 16px;cursor:pointer}.active{border-color:#fb010b;background:#311017}.links{display:flex;gap:22px;flex-wrap:wrap}main{display:grid;grid-template-columns:repeat(auto-fit,minmax(300px,1fr));gap:24px}article{background:#111419;border:1px solid #2b3039;border-radius:16px;padding:16px;min-width:0}article h2{font-size:16px;margin:0 0 16px;min-height:38px}article img{display:block;width:100%;height:560px;object-fit:contain;object-position:top;background:#080a0e;border-radius:8px}footer{display:flex;justify-content:space-between;gap:12px;margin-top:16px;font-size:12px;color:#a7afbc}[hidden]{display:none!important}</style><header><div class="eyebrow">PROPLAY / SLIPSTREAM / BATCH 5</div><h1>Policies, recovery & handoff</h1><p>Circuit map added. Policy layouts and recovery journeys built for review. Legal details and production integrations remain unconfirmed; this is an editable design prototype.</p><div class="links"><a href="Slipstream-Step-5-Review.pdf">Full review PDF ↗</a><a href="PLAN-STATUS.md">Done / next / deferred ↗</a><a href="policies/README.md">Policy drafts & missing facts ↗</a></div><nav>'''+buttons+'''</nav></header><main>'''+cards+'''</main><script>document.querySelectorAll('button').forEach(b=>b.onclick=()=>{document.querySelectorAll('button').forEach(x=>x.classList.toggle('active',x===b));document.querySelectorAll('article').forEach(x=>x.hidden=b.dataset.filter!=='all'&&x.dataset.group!==b.dataset.filter)})</script></html>'''
(root/'review-gallery.html').write_text(page)
print(json.dumps({'views':len(manifest),'pdfPages':len(writer.pages),'allFilesPresent':True}))
