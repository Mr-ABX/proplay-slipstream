from pathlib import Path
import calendar
import json
from datetime import datetime
from zoneinfo import ZoneInfo
from xml.sax.saxutils import escape
from reportlab.platypus import SimpleDocTemplate, Paragraph, Spacer
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.colors import HexColor
from pypdf import PdfReader, PdfWriter

ROOT = Path(__file__).resolve().parent
model = json.loads((ROOT / "race-data-model.json").read_text())
tz = ZoneInfo(model["viewerTimeZone"])
derived = []
for race in model["races"]:
    for session in race["sessions"]:
        dt = datetime.fromisoformat(session["startUtc"].replace("Z", "+00:00")).astimezone(tz)
        derived.append({"raceId": race["raceId"], "sessionId": session["sessionId"],
                        "date": dt.date().isoformat(), "time": dt.strftime("%H:%M"),
                        "zone": dt.tzname(), "name": session["name"]})
by_id = {row["sessionId"]: row for row in derived}
assert by_id["2026-us-fp1"]["time"] == "18:30"
assert by_id["2026-us-quali"]["zone"] == "BST"
assert by_id["2026-us-race"]["time"] == "20:00"
assert by_id["2026-us-race"]["zone"] == "GMT"
assert by_id["2026-sg-race"]["time"] == "13:00"
assert calendar.weekday(2026, 10, 1) == 3
output = {"viewerTimeZone": model["viewerTimeZone"], "derivedSessions": derived,
          "octoberMondayFirstGrid": calendar.monthcalendar(2026, 10),
          "checks": {"dateAwareTimezone": "passed", "BSTtoGMT": "passed", "OctoberGrid": "passed"}}
(ROOT / "handoff-derived.json").write_text(json.dumps(output, indent=2) + "\n")

export_dir = ROOT / "exports"
export_dir.mkdir(exist_ok=True)
styles = getSampleStyleSheet()
styles.add(ParagraphStyle(name="CoverTitle", fontName="Helvetica-Bold", fontSize=26,
                          leading=31, textColor=HexColor("#111419"), spaceAfter=20))
styles.add(ParagraphStyle(name="CoverBody", fontName="Helvetica", fontSize=11,
                          leading=16, spaceAfter=13, textColor=HexColor("#2B3039")))
styles.add(ParagraphStyle(name="SmallSource", fontName="Helvetica", fontSize=9,
                          leading=13, spaceAfter=8, textColor=HexColor("#555C68")))
cover = export_dir / "review-cover.pdf"
doc = SimpleDocTemplate(str(cover), pagesize=(595, 842),
                        leftMargin=44, rightMargin=44, topMargin=44, bottomMargin=44)
story = [Paragraph("SLIPSTREAM / BATCH 2", styles["SmallSource"]),
         Paragraph("Race details<br/>and calendar", styles["CoverTitle"]),
         Paragraph("Design review - 23 October 2026", styles["CoverBody"]),
         Spacer(1, 12)]
for heading, text in [
    ("Three main destinations", "Upcoming race detail, completed race detail and an October month calendar. Extra calendar states demonstrate 24 Oct, 25 Oct and 11 Oct; a reminder setup overlay is included."),
    ("One shared session model", "UTC timestamps are converted to Europe/London by date. The Sunday US race displays GMT, while practice and qualifying use BST."),
    ("Verified example data; static prototype", "US timetable/circuit facts and Singapore published top-five results were checked against Formula1.com on 23 Oct 2026. This is a pre-US-FP1 snapshot, not an integrated live feed. Published results are not a separately verified FIA final-status flag."),
    ("Images", "Existing artwork only. Austin is an AI venue concept. Singapore is an archival BugWarp venue-preparation photo (CC0), not a 2026 race photo."),
    ("What the prototype demonstrates", "Calendar day selections, agenda-to-race links, Back, reminder overlay and external source/map actions. Share, other dates and month arrows need further flows. Notifications are not scheduled by this design."),
]:
    story.append(Paragraph("<b>" + heading + "</b><br/>" + text, styles["CoverBody"]))
story.append(Spacer(1, 12))
for title, key in [("US official timetable", "usSchedule"), ("Singapore published results", "sgResult"),
                   ("2026 calendar", "calendar")]:
    url = escape(model["sourceURLs"][key], {'"': '&quot;'})
    story.append(Paragraph('<link href="' + url + '">' + title + "</link>", styles["SmallSource"]))
story.append(Paragraph("Full source/asset notes and implementation limits: README.md in the batch folder.", styles["SmallSource"]))
doc.build(story)
paths = [cover] + [export_dir / f"screen-{i:02d}.pdf" for i in range(1, 8)]
writer = PdfWriter()
for path in paths:
    if not path.exists():
        raise FileNotFoundError(f"Export missing: {path}")
    writer.append(str(path), import_outline=False)
out_path = ROOT / "Slipstream-Race-Calendar-Review-Batch-2.pdf"
with out_path.open("wb") as handle:
    writer.write(handle)
reader = PdfReader(str(out_path))
assert len(reader.pages) == 8
print(json.dumps({"pdf": str(out_path), "pages": len(reader.pages), "checks": output["checks"]}))

