from pathlib import Path
import json
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from pypdf import PdfWriter, PdfReader
ROOT = Path(__file__).resolve().parent
E = ROOT / "exports"
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="Title3", fontName="Helvetica-Bold", fontSize=27, leading=32, spaceAfter=20))
styles.add(ParagraphStyle(name="Body3", fontName="Helvetica", fontSize=11, leading=16, spaceAfter=15, textColor=HexColor("#2B3039")))
styles.add(ParagraphStyle(name="Small3", fontName="Helvetica", fontSize=9, leading=13, spaceAfter=10, textColor=HexColor("#626B78")))
cover = E / "review-cover.pdf"
story = [Paragraph("SLIPSTREAM / BATCH 3", styles["Small3"]),
         Paragraph("News reader<br/>and native ads", styles["Title3"]),
         Paragraph("Design review - 23 October 2026", styles["Body3"]), Spacer(1, 12)]
for title, text in [
    ("Three connected views", "Original guide reader, attributed source-link view and an editorial feed-placement example."),
    ("Two reusable ad patterns", "Full-media and compact masters use flexible text layout and expose headline, body, advertiser and CTA properties. The feed contains one full-media instance after three editorial items."),
    ("Content is clearly identified", "The guide is original Slipstream prose based on the official US timetable. The source view is a summary plus publisher link. Austin imagery is an existing AI venue concept, labelled as an illustration. Other explainer cards are editorial drafts."),
    ("Demo ads, not live ads", "Weekend Journal is fictional example creative. The info symbol reserves space for SDK AdChoices; the real overlay and advertiser assets must come from the SDK. Ad clicks, revenue and consent flows are not implemented."),
    ("Review limits", "Save, Share, Saved-tab and extra explainer routes need later flows. Prototype links were inspected structurally; no live device/backend or SDK-compliance certification is claimed."),
    ("Preservation", "All 6,164 pre-existing nodes were unchanged in the audit. No visible new text overflow was found. Full implementation notes and sources are in README.md."),
]:
    story.append(Paragraph("<b>" + title + "</b><br/>" + text, styles["Body3"]))
story.append(Spacer(1, 8))
story.append(Paragraph('<link href="https://support.google.com/admob/answer/6239795?hl=en-GB">Google native ad elements</link> | <link href="https://developers.google.com/admob/flutter/native">Flutter implementation options</link>', styles["Small3"]))
doc = SimpleDocTemplate(str(cover), pagesize=(595,842), leftMargin=44, rightMargin=44, topMargin=44, bottomMargin=44)
doc.build(story)
assert len(PdfReader(str(cover)).pages) == 1
writer = PdfWriter()
for p in [cover] + [E / f"screen-{i:02d}.pdf" for i in range(1,6)]:
    writer.append(str(p), import_outline=False)
out = ROOT / "Slipstream-News-Ads-Review-Batch-3.pdf"
with out.open("wb") as handle:
    writer.write(handle)
reader = PdfReader(str(out))
assert len(reader.pages) == 6
print(json.dumps({"pdf": str(out), "pages": len(reader.pages)}))

