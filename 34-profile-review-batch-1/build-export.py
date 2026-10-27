from pathlib import Path
from pypdf import PdfReader, PdfWriter
from reportlab.pdfgen import canvas
from reportlab.lib.pagesizes import A4

root = Path(__file__).resolve().parent
cover = root / 'exports' / 'review-cover.pdf'
c = canvas.Canvas(str(cover), pagesize=A4)
c.setTitle('Slipstream — Profile review batch 1')
c.setFillColorRGB(8/255, 10/255, 14/255)
c.rect(0, 0, A4[0], A4[1], stroke=0, fill=1)
c.setFillColorRGB(251/255, 1/255, 11/255)
c.rect(48, 716, 64, 4, stroke=0, fill=1)
c.setFillColorRGB(.96, .96, .97)
c.setFont('Helvetica-Bold', 26)
c.drawString(48, 665, 'Slipstream / Profile review')
c.setFont('Helvetica', 14)
lines = [
    'Batch 1 - 23 October 2026', '',
    'Driver Overview / Driver Results',
    'Constructor Overview / Constructor Results', '',
    'DESIGN REVIEW - NOT A LIVE DATA FEED', '',
    'Charts, recent form, result rows and team KPIs are illustrative.',
    'Driver identity and headline statistics were checked on the',
    'official driver profile. See the project README for the source.', '',
    '19 local variables / 9 text styles / 2 reusable masters', '',
    'Overview and Results links are set in the Figma review.',
    'Other controls are visual states, not finished app functionality.', '',
    'Existing screens and assets were preserved.',
]
y = 616
for line in lines:
    c.drawString(48, y, line)
    y -= 25
c.save()
w = PdfWriter()
for path in [cover] + [root / 'exports' / f'screen-{n:02d}.pdf' for n in range(1,5)]:
    for page in PdfReader(path).pages:
        w.add_page(page)
w.add_metadata({'/Title': 'Slipstream - Profile review batch 1 (illustrative data)'})
output = root / 'Slipstream-Profile-Review-Batch-1.pdf'
with output.open('wb') as f:
    w.write(f)
assert len(PdfReader(output).pages) == 5
print(str(output))
