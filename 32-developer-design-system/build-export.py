from pathlib import Path
import json
from pypdf import PdfReader, PdfWriter
from PIL import Image, ImageDraw

ROOT = Path(__file__).resolve().parent
writer = PdfWriter()
for number in range(1, 4):
    source = PdfReader(ROOT / 'exports' / f'page-{number:02d}.pdf')
    assert len(source.pages) == 1
    writer.add_page(source.pages[0])
writer.add_metadata({'/Title': 'Slipstream — Developer Design System v1', '/Author': 'ProPlay / Slipstream'})
output = ROOT / 'Slipstream-Developer-Design-System-v1.pdf'
with output.open('wb') as stream:
    writer.write(stream)
assert len(PdfReader(output).pages) == 3

sheet = Image.new('RGB', (1256, 470), '#D9DAD7')
draw = ImageDraw.Draw(sheet)
for index, node in enumerate(['52-2911', '52-2912', '52-2913']):
    preview = Image.open(ROOT / 'previews' / f'{node}.png').convert('RGB')
    preview.thumbnail((400, 427), Image.Resampling.LANCZOS)
    x = 14 + index * 414
    sheet.paste(preview, (x, 12))
    draw.text((x, 447), ['01 / Foundations', '02 / Core components', '03 / Build & copy'][index], fill='#161B22')
sheet.save(ROOT / 'previews' / 'developer-overview.jpg', quality=92)
print(json.dumps({'pdf': str(output), 'pages': 3, 'bytes': output.stat().st_size}))
