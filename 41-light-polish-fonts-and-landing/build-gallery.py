from pathlib import Path
import json, html
from PIL import Image, ImageDraw, ImageFont
ROOT=Path(__file__).resolve().parent
m=json.loads((ROOT/"design-manifest.json").read_text())
pngs={x["nodeId"]:Path(x["path"]) for x in m["pngs"]}
groups=list(dict.fromkeys(x["group"] for x in m["items"]))
tabs="".join(f'<button type="button" class="tab" data-group="group{i}" aria-pressed="{str(i==0).lower()}">{html.escape(g)}</button>' for i,g in enumerate(groups))
sections=[]
for i,g in enumerate(groups):
    cards=[]
    for q in (v for v in m["items"] if v["group"]==g):
        p=pngs[q["id"]]
        if not p.exists(): raise RuntimeError(f"Missing {p}")
        src=p.relative_to(ROOT).as_posix()
        title=q["label"].title()
        cards.append(f'<figure><button class="preview" type="button" data-src="{src}" data-caption="{html.escape(title)}" aria-label="Enlarge {html.escape(title)}"><img loading="lazy" src="{src}" alt="{html.escape(title)}"></button><figcaption>{html.escape(title)}<small>{q["id"]}</small></figcaption></figure>')
    sections.append(f'<section id="group{i}" {"hidden" if i else ""}><h2>{html.escape(g)}</h2><div class="grid">{"".join(cards)}</div></section>')
old=(ROOT.parent/"40-light-mode-and-onboarding"/"review-gallery.html").read_text()
head=old.split("<body>")[0].replace("<title>Slipstream — light mode and first run</title>","<title>Slipstream — refinement review</title>")
tail="<dialog"+old.split("<dialog",1)[1]
body='<body><main><div class="eyebrow">PROPLAY / SLIPSTREAM · REFINEMENT REVIEW</div><h1>Refine the look. Keep the work.</h1><p>Separate copies of the light app and first-run flows, the selected Chakra Petch heading comparison, and an app-focused landing wireframe. Original designs remain preserved.</p><div class="meta"><span>7 light views</span><span>12 first-run views</span><span>Manrope / Chakra Petch</span><span>Desktop / mobile wireframes</span></div><div class="links"><a href="README.md">Short handoff</a><a href="PLAN.md">Plan</a><a href="exports/Font-Shortlist.pdf">Font PDF</a><a href="exports/Landing-Desktop-Wireframe.pdf">Desktop PDF</a><a href="exports/Landing-Mobile-Wireframe.pdf">Mobile PDF</a></div><aside><p>Fixed Figma compositions do not prove responsive behaviour in Flutter. Some inherited small metadata still needs a readability pass. The landing page is a wireframe; preview tabs and FAQ motion are proposed interactions, not a live site.</p></aside><nav aria-label="Preview groups">'+tabs+'</nav>'+''.join(sections)+'<footer>All 15,766 original working-page nodes are preserved; one added source image was retained. 173 expected destinations checked. App sports data remains inherited sample content. Research and asset provenance are linked in the handoff.</footer></main>'
(ROOT/"review-gallery.html").write_text(head+body+tail)
# Side-by-side type comparison using native frame exports.
font="/System/Library/Fonts/Supplemental/Arial.ttf"
small=ImageFont.truetype(font,20)
canvas=Image.new("RGB",(860,1510),"#eef0f4")
draw=ImageDraw.Draw(canvas)
for i,(key,label) in enumerate([(m["homeComparison"]["manrope"],"A / MANROPE"),(m["homeComparison"]["chakra"],"B / CHAKRA PETCH HEADINGS")]):
    img=Image.open(pngs[key]).convert("RGB")
    if img.size!=(390,1392): raise RuntimeError(f"Unexpected Home size {img.size}")
    x=25+i*430
    draw.text((x,24),label,font=small,fill="#15191f")
    canvas.paste(img,(x,80))
canvas.save(ROOT/"previews"/"Home-Manrope-vs-Chakra-Petch.png")
print(json.dumps({"gallery":str(ROOT/"review-gallery.html"),"groups":len(groups),"native_previews":len(pngs),"comparison":str(ROOT/"previews"/"Home-Manrope-vs-Chakra-Petch.png"),"pdfs":len(m["pdfs"])},indent=2))

