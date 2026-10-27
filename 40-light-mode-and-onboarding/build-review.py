from pathlib import Path
import json, html, shutil
from PIL import Image, ImageDraw, ImageFont
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
manifest_path = ROOT / "design-manifest.json"
m = json.loads(manifest_path.read_text())
pages = ROOT / "exports" / "pages"
pages.mkdir(parents=True, exist_ok=True)
for record in m["pdfs"]:
    old = Path(record["path"])
    dest = pages / old.name
    if old.exists() and old != dest:
        shutil.move(str(old), str(dest))
    if not dest.exists():
        raise RuntimeError(f"Missing PDF: {dest}")
    record["path"] = str(dest)
    if len(PdfReader(dest).pages) != 1:
        raise RuntimeError(f"Expected one native page: {dest}")
for name, group in [
    ("Slipstream-Light-Major-Screens.pdf", lambda x: x["group"] == "major-light"),
    ("Slipstream-Onboarding-Dark-and-Light.pdf", lambda x: x["group"].startswith("onboarding-"))
]:
    writer = PdfWriter()
    for record in filter(group, m["pdfs"]):
        writer.append(record["path"])
    writer.add_metadata({"/Title": name.removesuffix(".pdf"), "/Subject": "Design review — native Figma frame exports, 26 October 2026"})
    with (ROOT / "exports" / name).open("wb") as out:
        writer.write(out)
manifest_path.write_text(json.dumps(m, indent=2) + "\n")

pngs = {x["nodeId"]: Path(x["path"]) for x in m["pngs"]}
for item in m["items"]:
    if item["id"] not in pngs or not pngs[item["id"]].exists():
        raise RuntimeError(f'Missing image {item["id"]}')
    im = Image.open(pngs[item["id"]])
    if im.width != 390 or im.height < 590:
        raise RuntimeError(f'Unexpected frame export {item["id"]}: {im.size}')
labels = {
    "major-light": ("Light major screens", "Seven familiar views, translated into light mode."),
    "onboarding-dark": ("First run · Dark", "Splash and five short onboarding destinations."),
    "onboarding-light": ("First run · Light", "The same setup flow, using the light palette."),
    "supporting": ("Selection examples", "Four driver and four team choices in each theme. These are prototype states, not persistent storage.")
}
tabs = "".join(f'<button type="button" class="tab" data-group="{g}" aria-pressed="{str(i == 0).lower()}">{html.escape(v[0])}</button>' for i,(g,v) in enumerate(labels.items()))
sections = []
for i,(group,(title,desc)) in enumerate(labels.items()):
    cards = []
    for item in (x for x in m["items"] if x["group"] == group):
        src = pngs[item["id"]].relative_to(ROOT).as_posix()
        caption = item["label"] + (" · " + item["theme"].title() if group == "supporting" else "")
        cards.append(f'<figure><button class="preview" type="button" data-src="{src}" data-caption="{html.escape(caption)}" aria-label="Enlarge {html.escape(caption)}"><img loading="lazy" src="{src}" alt="{html.escape(caption)}"></button><figcaption>{html.escape(caption)}<small>{item["id"]}</small></figcaption></figure>')
    sections.append(f'<section id="{group}" {"hidden" if i else ""}><h2>{html.escape(title)}</h2><p>{html.escape(desc)}</p><div class="grid">{"".join(cards)}</div></section>')
document = '''<!doctype html><html lang="en"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1"><title>Slipstream — light mode and first run</title><style>
:root{font-family:Inter,Arial,sans-serif;color:#15191f;background:#f5f6f8;color-scheme:light}*{box-sizing:border-box}body{margin:0}main{max-width:1580px;margin:auto;padding:44px 28px 80px}.eyebrow{color:#c9000a;font-size:12px;letter-spacing:.16em;font-weight:700}h1{font-family:Manrope,Arial,sans-serif;font-size:clamp(30px,4vw,52px);letter-spacing:-.04em;margin:16px 0}p{color:#586271;line-height:1.6;max-width:900px}.meta{display:flex;gap:12px;flex-wrap:wrap;margin:24px 0}.meta span{background:#fff;border:1px solid #d8dee7;padding:10px 14px;border-radius:10px}.links a{color:#c9000a;margin-right:24px;line-height:2}nav{display:flex;gap:10px;flex-wrap:wrap;padding:24px 0 10px;position:sticky;top:0;background:#f5f6f8f5;backdrop-filter:blur(10px);z-index:2}button{font:inherit;cursor:pointer}.tab{border:1px solid #d8dee7;border-radius:12px;background:#fff;color:#586271;padding:13px 18px;min-height:48px}.tab[aria-pressed=true]{background:#d40009;color:#fff;border-color:#d40009}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(245px,1fr));gap:24px;align-items:start}figure{margin:0;border:1px solid #d8dee7;border-radius:18px;padding:14px;background:#fff}.preview{display:flex;justify-content:center;align-items:start;border:0;background:#e9ecf1;border-radius:12px;padding:12px;width:100%;overflow:hidden;min-height:400px}.preview img{display:block;width:auto;max-width:100%;max-height:720px;height:auto;border-radius:8px}figcaption{font-weight:700;font-size:14px;padding:16px 4px 2px}small{display:block;color:#586271;font-size:11px;margin-top:5px;font-weight:400}aside{border-left:3px solid #fb010b;padding:0 16px;margin:32px 0}dialog{border:0;padding:16px;border-radius:18px;background:#20242c;color:white;max-width:96vw;max-height:95vh}dialog::backdrop{background:#080a0ee0}.dialog-head{display:flex;align-items:center;justify-content:space-between;gap:20px;margin-bottom:14px}dialog button{color:white;background:#3a404b;border:0;border-radius:8px;padding:10px 16px;min-height:44px}dialog img{display:block;max-width:90vw;max-height:80vh;width:auto;height:auto;margin:auto}footer{margin-top:50px;color:#586271;font-size:12px}a{color:#c9000a}:focus-visible{outline:3px solid #2d5e9f;outline-offset:3px}[hidden]{display:none!important}
</style></head><body><main><div class="eyebrow">PROPLAY / SLIPSTREAM · 26 OCTOBER 2026</div><h1>Light mode. A simpler first lap.</h1><p>Designs from the connected team file. All original dark screens were preserved. Select a group, then click a preview to enlarge it.</p><div class="meta"><span><b>7</b> light major views</span><span><b>12</b> dark/light first-run screens</span><span><b>16</b> supporting picker states</span></div><div class="links"><a href="exports/Slipstream-Light-Major-Screens.pdf">Light screens PDF</a><a href="exports/Slipstream-Onboarding-Dark-and-Light.pdf">Onboarding PDF</a><a href="README.md">Handoff notes</a></div><aside><p>These are reviewable designs. Prototype choices do not save preferences or grant notification permission. Existing detail links still open dark inner screens; their light versions were outside this pass. Sports data inherited from the source designs is sample content.</p></aside><nav aria-label="Preview groups">''' + tabs + "</nav>" + "".join(sections) + '''<footer>Originals preserved: 11,574 pre-existing working-page nodes unchanged. 173 expected destinations checked. Built with Figwright. Source credits and platform guidance are linked in README.md.</footer></main><dialog id="viewer"><div class="dialog-head"><strong id="caption"></strong><button id="close" type="button">Close</button></div><img id="large" alt=""></dialog><script>
const tabs=[...document.querySelectorAll(".tab")],panels=[...document.querySelectorAll("main>section")];
tabs.forEach(button=>button.addEventListener("click",()=>{tabs.forEach(b=>b.setAttribute("aria-pressed",String(b===button)));panels.forEach(p=>p.hidden=p.id!==button.dataset.group);}));
const dialog=document.querySelector("#viewer"),large=document.querySelector("#large");
document.querySelectorAll(".preview").forEach(b=>b.addEventListener("click",()=>{large.src=b.dataset.src;large.alt=b.dataset.caption;document.querySelector("#caption").textContent=b.dataset.caption;dialog.showModal();}));
document.querySelector("#close").addEventListener("click",()=>dialog.close());
dialog.addEventListener("click",event=>{if(event.target===dialog)dialog.close();});
</script></body></html>'''
(ROOT / "review-gallery.html").write_text(document)

# A compact contact sheet of native frame exports; source files are never modified.
chosen = ["115:5182", "115:5430", m["onboarding"]["light"]["welcome"], m["onboarding"]["dark"]["driver"]]
names = ["HOME / LIGHT", "CONSTRUCTORS / LIGHT", "WELCOME / LIGHT", "PICK A DRIVER / DARK"]
sheet = Image.new("RGB", (1260, 800), "#eef0f4")
draw = ImageDraw.Draw(sheet)
font_file = "/System/Library/Fonts/Supplemental/Arial.ttf"
font = ImageFont.truetype(font_file, 19)
head = ImageFont.truetype(font_file, 28)
draw.text((30, 28), "SLIPSTREAM  /  LIGHT MODE + FIRST RUN", font=head, fill="#15191f")
draw.text((30, 70), "7 light major screens · 12 first-run views · Dark originals preserved", font=font, fill="#586271")
for i,(key,name) in enumerate(zip(chosen,names)):
    x = 28 + i * 310
    draw.rounded_rectangle((x,120,x+292,770),radius=16,fill="white",outline="#d8dee7")
    img=Image.open(pngs[key]).convert("RGB")
    img.thumbnail((268,590))
    sheet.paste(img,(x+(292-img.width)//2,138))
    draw.text((x+14,737),name,font=ImageFont.truetype(font_file,15),fill="#15191f")
sheet.save(ROOT / "previews" / "review-contact-sheet.png")
print(json.dumps({"gallery":str(ROOT/"review-gallery.html"),"light_pdf_pages":len(PdfReader(ROOT/"exports"/"Slipstream-Light-Major-Screens.pdf").pages),"onboarding_pdf_pages":len(PdfReader(ROOT/"exports"/"Slipstream-Onboarding-Dark-and-Light.pdf").pages),"native_pngs":len(m["pngs"]),"contact_sheet":str(ROOT/"previews"/"review-contact-sheet.png")},indent=2))

