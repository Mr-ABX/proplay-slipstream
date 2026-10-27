from pathlib import Path
import json
from io import BytesIO
from html import escape
from reportlab.pdfgen import canvas
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter, PageObject, Transformation

ROOT = Path(__file__).resolve().parent
E = ROOT / "exports"
manifest = json.loads((ROOT / "review-manifest.json").read_text())
ids, groups = manifest["ids"], manifest["groups"]
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle4", fontName="Helvetica-Bold", fontSize=27, leading=32, spaceAfter=20))
styles.add(ParagraphStyle(name="CoverBody4", fontName="Helvetica", fontSize=11, leading=16, spaceAfter=15, textColor=HexColor("#2B3039")))
styles.add(ParagraphStyle(name="CoverSmall4", fontName="Helvetica", fontSize=9, leading=13, spaceAfter=12, textColor=HexColor("#626B78")))
meta = {
 "wallpapersRecords": ("Wallpapers and records", "Slipstream-Wallpapers-Records-Batch-4.pdf", [
    "Seven primary views: a gallery, four wallpaper previews and two record tabs.",
    "Wallpapers are native phone-crop previews of existing landscape AI concepts. Download and redistribution approval is pending; no production phone exports are supplied.",
    "Title records use completed seasons through 2025. Equal driver totals share ranks. Sources and scope are in README.md.",
    "The supplied racing-waves image is used here as a quiet inner-page header."]),
 "personalisation": ("Personalisation and saved stories", "Slipstream-Personalisation-Batch-4.pdf", [
    "Seven primary views: Your paddock, saved/remove/empty states, driver/team pickers and Appearance.",
    "Basic links demonstrate Remove/Undo and independent favourite choices starting from Antonelli + Mercedes.",
    "The current Figma plan rejects multi-action and Set Variable prototype actions. Linked states are used; combined persistent preferences are not simulated.",
    "Search is a visual input. Driver/team examples are not a complete verified roster."]),
 "settingsSupport": ("Settings and support", "Slipstream-Settings-Support-Batch-4.pdf", [
    "Six primary views: settings, notifications, help, empty and filled feedback forms, and confirmation.",
    "The quieter native gradient and vector grain are used for these utility headers.",
    "Feedback is not sent, device settings are not changed and no notifications are scheduled by the prototype.",
    "Legal/About destinations and broader edge-state/handoff integration remain for Step 5."])
}
for group, (title, filename, notes) in meta.items():
    cover = E / (group + "-cover.pdf")
    story = [Paragraph("SLIPSTREAM / BATCH 4", styles["CoverSmall4"]),
             Paragraph(title, styles["CoverTitle4"]),
             Paragraph("Design review - 23 October 2026", styles["CoverBody4"]), Spacer(1, 20)]
    for text in notes:
        story.append(Paragraph(text, styles["CoverBody4"]))
    story.append(Spacer(1, 12))
    story.append(Paragraph("All 6,410 pre-existing nodes were preserved. New visible text bounds and representative basic links were checked. No live-device/backend test is claimed.", styles["CoverSmall4"]))
    SimpleDocTemplate(str(cover), pagesize=(595,842), leftMargin=44, rightMargin=44, topMargin=44, bottomMargin=44).build(story)
    writer = PdfWriter()
    for path in [cover] + [E / f"{group}-{i:02d}.pdf" for i in range(1,len(groups[group])+1)]:
        writer.append(str(path), import_outline=False)
    with (ROOT / filename).open("wb") as handle:
        writer.write(handle)
    assert len(PdfReader(str(ROOT / filename)).pages) == len(groups[group]) + 1

buffer = BytesIO()
c = canvas.Canvas(buffer, pagesize=(900,360))
c.setFillColor(HexColor("#080A0E")); c.rect(0,0,900,360,fill=1,stroke=0)
c.setFillColor(HexColor("#F4F5F7")); c.setFont("Helvetica-Bold",15)
c.drawString(30,333,"A / Supplied racing waves"); c.drawString(480,333,"B / Native gradient + grain")
c.setFillColor(HexColor("#A7AFBC")); c.setFont("Helvetica",11)
c.drawString(30,55,"Suggested for wallpapers and records.")
c.drawString(480,55,"Suggested for personalisation, settings and support.")
c.setFont("Helvetica",9); c.drawString(30,24,"Same content and controls. Home and existing main-page headers remain unchanged.  |  23 Oct 2026")
c.save(); buffer.seek(0)
comparison = PdfReader(buffer).pages[0]
a = PdfReader(str(E / "headers-01.pdf")).pages[0]
b = PdfReader(str(E / "headers-02.pdf")).pages[0]
comparison.merge_transformed_page(a, Transformation().translate(tx=30,ty=90))
comparison.merge_transformed_page(b, Transformation().translate(tx=480,ty=90))
writer = PdfWriter(); writer.add_page(comparison)
with (ROOT / "Slipstream-Header-Comparison.pdf").open("wb") as handle:
    writer.write(handle)

labels = manifest["labels"]
def card(key):
    image = "previews/" + ids[key].replace(":","-") + ".png"
    label = escape(labels[key])
    return f'<a class="card" href="{image}" target="_blank"><img loading="lazy" src="{image}" alt="{label}"><div>{label}</div></a>'
parts = []
for group, (title, filename, notes) in meta.items():
    parts.append(f'<section id="{group}"><h2>{escape(title)}</h2><p>{len(groups[group])} review views · <a href="{filename}">Open vector PDF</a></p><div class="grid">')
    parts.extend(card(k) for k in groups[group])
    parts.append("</div></section>")
header_cards = "".join(card(k) for k in groups["headers"])
html = '''<!doctype html><html lang="en"><meta charset="utf-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>Slipstream — Batch 4 review</title><style>
:root{color-scheme:dark}*{box-sizing:border-box}body{margin:0;background:#080a0e;color:#f4f5f7;font:16px/1.6 Arial,sans-serif}
main{max-width:1280px;margin:auto;padding:36px 24px 80px}h1{font-size:32px;line-height:1.2;margin-bottom:14px}h2{font-size:24px}p{color:#a7afbc;max-width:900px}
a{color:#f4f5f7;text-underline-offset:4px}nav{display:flex;gap:12px;flex-wrap:wrap;margin:28px 0}
nav a,.pill{padding:9px 16px;border:1px solid #2b3039;border-radius:10px;background:#111419;text-decoration:none}
section{padding-top:28px;margin-top:30px;border-top:1px solid #2b3039}.grid{display:grid;grid-template-columns:repeat(auto-fit,minmax(230px,1fr));gap:20px}
.card{display:block;background:#111419;border:1px solid #2b3039;border-radius:14px;overflow:hidden;text-decoration:none}
.card img{display:block;width:100%;height:480px;object-fit:contain;object-position:top;background:#080a0e}.card div{padding:12px 16px;font-size:14px;min-height:65px}
.headers{grid-template-columns:repeat(2,minmax(0,1fr))}.headers img{height:auto}.headers .card div{min-height:0}.note{padding:18px 20px;background:#111419;border-left:3px solid #fb010b;border-radius:10px;color:#a7afbc}
small{color:#a7afbc}@media(max-width:620px){.headers{grid-template-columns:1fr}h1{font-size:28px}}
</style><main><small>SLIPSTREAM / BATCH 4 · 23 OCT 2026</small>
<h1>More useful pages. Quieter headers.</h1>
<p>20 primary review views, two header treatments and supporting linked states in Figma. Click a screen to open its full-resolution preview.</p>
<nav><a href="#headers">Header comparison</a><a href="#wallpapersRecords">Wallpapers & records</a><a href="#personalisation">Personalisation</a><a href="#settingsSupport">Settings & support</a></nav>
<div class="note">Design prototypes only. Downloads await usage approval. No feedback is sent and no device settings are changed. Favourite paths are independent linked examples, with no persistent preference storage simulated.</div>
<section id="headers"><h2>Header comparison</h2><p>A: supplied image for visually led subpages. B: subtle editable gradient for utilities. <a href="Slipstream-Header-Comparison.pdf">Open side-by-side PDF</a></p><div class="grid headers">''' + header_cards + '''</div></section>''' + "".join(parts) + '''<section><h2>Handoff notes</h2><p>All 6,410 pre-existing nodes remain unchanged. <a href="README.md">Read scope, sources and implementation limits</a>. Supporting preview states are in Figma sections 13B / 14B and the previews/states folder.</p></section></main></html>'''
(ROOT / "review-gallery.html").write_text(html)
print(json.dumps({"gallery":str(ROOT/"review-gallery.html"),"pdfs":[v[1] for v in meta.values()]+["Slipstream-Header-Comparison.pdf"],"primary_views":20,"headers":2}))

