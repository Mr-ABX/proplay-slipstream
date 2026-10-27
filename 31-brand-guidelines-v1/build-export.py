from pathlib import Path
import json
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
PAGES = ['47-2616', '47-2617', '47-2618', '51-2764', '51-2765', '51-2766', '51-2767', '51-2768']
writer = PdfWriter()
for number in range(1, 9):
    reader = PdfReader(ROOT / 'exports' / f'page-{number:02d}.pdf')
    assert len(reader.pages) == 1
    page = reader.pages[0]
    page.scale_to(841.8898, 595.2756)
    writer.add_page(page)
writer.add_metadata({'/Title': 'Slipstream — Brand Guidelines v1.0', '/Author': 'ProPlay / Slipstream', '/Subject': 'Manrope primary · Inter secondary · #FB010B'})
output = ROOT / 'Slipstream-Brand-Guidelines-v1.0.pdf'
with output.open('wb') as stream:
    writer.write(stream)
assert len(PdfReader(output).pages) == 8

sheet = Image.new('RGB', (1280, 514), '#D9DAD7')
draw = ImageDraw.Draw(sheet)
for index, node in enumerate(PAGES):
    preview = Image.open(ROOT / 'previews' / f'{node}.png').convert('RGB')
    preview.thumbnail((300, 213), Image.Resampling.LANCZOS)
    x, y = 16 + index % 4 * 316, 16 + index // 4 * 249
    sheet.paste(preview, (x, y))
    draw.text((x, y + 220), f'{index+1:02d} / Slipstream', fill='#161B22')
sheet.save(ROOT / 'previews' / 'guide-overview.jpg', quality=92)
print(json.dumps({'pdf': str(output), 'pages': 8, 'bytes': output.stat().st_size, 'overview': str(ROOT / 'previews' / 'guide-overview.jpg')}))
