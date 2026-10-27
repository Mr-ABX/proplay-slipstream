"""Create local Word copies of ProPlay's editable Markdown documents.

Run with the bundled Python runtime that includes python-docx.
No network, external writes or third-party uploads.
"""
from pathlib import Path
from io import BytesIO
import json
import re
from zipfile import ZipFile
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.enum.text import WD_ALIGN_PARAGRAPH
from PIL import Image

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / 'exports'
OUT.mkdir(exist_ok=True)
LINK_RE = re.compile(r'\[([^\]]+)\]\((https?://[^\s)]+)\)')
TOKENS = re.compile(r'\[([^\]]+)\]\((https?://[^\s)]+)\)|\*\*([^*]+)\*\*|`([^`]+)`|(https?://[^\s|]+)')


def link(paragraph, label, url):
    rel = paragraph.part.relate_to(
        url,
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/hyperlink',
        is_external=True,
    )
    el = OxmlElement('w:hyperlink')
    el.set(qn('r:id'), rel)
    run = OxmlElement('w:r')
    props = OxmlElement('w:rPr')
    color = OxmlElement('w:color')
    color.set(qn('w:val'), '087F8C')
    props.append(color)
    underline = OxmlElement('w:u')
    underline.set(qn('w:val'), 'single')
    props.append(underline)
    run.append(props)
    text = OxmlElement('w:t')
    text.text = label
    run.append(text)
    el.append(run)
    paragraph._p.append(el)


def inline(paragraph, text):
    pos = 0
    for match in TOKENS.finditer(text):
        paragraph.add_run(text[pos:match.start()])
        if match.group(1):
            link(paragraph, match.group(1), match.group(2))
        elif match.group(3):
            paragraph.add_run(match.group(3)).bold = True
        elif match.group(4):
            run = paragraph.add_run(match.group(4))
            run.font.name = 'Consolas'
            run.font.size = Pt(9)
        else:
            url = match.group(5).rstrip('.,;')
            link(paragraph, url, url)
            paragraph.add_run(match.group(5)[len(url):])
        pos = match.end()
    paragraph.add_run(text[pos:])


def make_doc(title, subtitle, private=False):
    doc = Document()
    doc.core_properties.title = title
    doc.core_properties.subject = 'ProPlay project research — 7 October 2026'
    doc.core_properties.author = 'ProPlay research workspace'
    for section in doc.sections:
        section.page_width = Inches(8.27)
        section.page_height = Inches(11.69)
        section.top_margin = section.bottom_margin = Inches(.72)
        section.left_margin = section.right_margin = Inches(.7)
        section.header_distance = section.footer_distance = Inches(.3)
        hp = section.header.paragraphs[0]
        hp.text = 'PROPLAY  /  ' + ('PRIVATE PREPARATION' if private else 'RESEARCH & DECISIONS')
        hp.runs[0].font.size = Pt(8)
        hp.runs[0].font.color.rgb = RGBColor.from_string('64748B')
        fp = section.footer.paragraphs[0]
        fp.alignment = WD_ALIGN_PARAGRAPH.RIGHT
        fp.add_run('7 October 2026  ·  Page ')
        field = OxmlElement('w:fldSimple')
        field.set(qn('w:instr'), 'PAGE')
        fp._p.append(field)
        for run in fp.runs:
            run.font.size = Pt(8)
    normal = doc.styles['Normal']
    normal.font.name = 'Aptos'
    normal.font.size = Pt(10)
    normal.paragraph_format.space_after = Pt(6)
    normal.paragraph_format.line_spacing = 1.12
    for level, size in [(1, 21), (2, 15), (3, 12), (4, 11)]:
        style = doc.styles[f'Heading {level}']
        style.font.name = 'Aptos Display'
        style.font.size = Pt(size)
        style.font.color.rgb = RGBColor.from_string('122C45' if level == 1 else '087F8C')
        style.paragraph_format.space_before = Pt(12)
        style.paragraph_format.space_after = Pt(6)
    doc.add_heading(title, 0)
    doc.add_paragraph(subtitle)
    return doc


def add_table(doc, lines):
    rows = [[cell.strip() for cell in line.strip().strip('|').split('|')] for line in lines]
    rows = [r for r in rows if not all(re.fullmatch(r':?-+:?', c) for c in r)]
    table = doc.add_table(rows=0, cols=max(map(len, rows)))
    table.style = 'Light Shading Accent 1'
    for ri, data in enumerate(rows):
        cells = table.add_row().cells
        for ci, value in enumerate(data):
            p = cells[ci].paragraphs[0]
            p.paragraph_format.space_after = Pt(3)
            inline(p, value)
            for run in p.runs:
                run.font.size = Pt(8)
                if ri == 0:
                    run.bold = True
        if ri == 0:
            header = OxmlElement('w:tblHeader')
            table.rows[ri]._tr.get_or_add_trPr().append(header)
    doc.add_paragraph()


def add_markdown(doc, source, page_break=True):
    if page_break:
        doc.add_page_break()
    lines = source.read_text().splitlines()
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        if line.startswith('|') and i + 1 < len(lines) and lines[i + 1].strip().startswith('|'):
            block = []
            while i < len(lines) and lines[i].strip().startswith('|'):
                block.append(lines[i])
                i += 1
            add_table(doc, block)
            continue
        heading = re.match(r'^(#{1,4})\s+(.+)', line)
        if heading:
            p = doc.add_paragraph(style=f'Heading {len(heading.group(1))}')
            inline(p, heading.group(2))
        elif line.startswith('- '):
            inline(doc.add_paragraph(style='List Bullet'), line[2:])
        elif re.match(r'^\d+\. ', line):
            inline(doc.add_paragraph(style='List Number'), re.sub(r'^\d+\. ', '', line))
        elif line.startswith('>'):
            p = doc.add_paragraph(style='Quote')
            inline(p, line.lstrip('> ').strip())
        else:
            inline(doc.add_paragraph(), line)
        i += 1


MAIN_FILES = [
    '01-research/competitor-and-market-research.md',
    '01-research/sensor-tower-competitor-revenue-comparison.md',
    '01-research/paid-features-and-commercial-evidence.md',
    '02-product/app-and-website-audit.md',
    '02-product/product-strategy-and-community-plan.md',
    '02-product/useful-mvp-data-and-organic-growth-plan.md',
    '03-business/monetization-and-unit-economics.md',
    '03-business/uk-legal-and-compliance.md',
    '06-roadmap/high-level-90-day-roadmap.md',
    '01-research/competitor-sources.md',
    '01-research/commercial-sources.md',
    '03-business/legal-sources.md',
    '01-research/product-observation-sources.md',
    '01-research/sensor-tower-purple-sector-check.md',
]

main = make_doc('ProPlay — Detailed Research Dossier',
                'Competitors, current product, audience, community, economics, UK issues and a 90-day roadmap. '
                'Prepared 7 October 2026. Review assumptions and unresolved facts before sharing or committing.')
main.add_paragraph('This is the detailed research document, not a summary. '
                   'Evidence labels and source limits remain in each chapter. No app installation, code audit, '
                   'private analytics review or founder-specific legal determination was performed. '
                   'Financial scenarios and suggested thresholds are illustrative. Private earnings and '
                   'negotiation advice are kept in a separate document.')
main.add_heading('Contents', 1)
for n, filename in enumerate(MAIN_FILES, 1):
    heading = (ROOT / filename).read_text().splitlines()[0].lstrip('# ')
    main.add_paragraph(f'{n}. {heading}')
main.add_paragraph('Appendix: twelve supplied app screenshots, with exact source-name manifest in the workspace.')
for filename in MAIN_FILES:
    add_markdown(main, ROOT / filename)

for start in range(1, 13, 2):
    main.add_page_break()
    main.add_heading(f'Screenshot appendix — {start:02d} / {start + 1:02d}', 1)
    main.add_paragraph('Static reference images only. Findings refer to these numbered files; functionality is untested.')
    table = main.add_table(rows=1, cols=2)
    for ci, number in enumerate([start, start + 1]):
        cell = table.cell(0, ci)
        cell.paragraphs[0].add_run(f'screen-{number:02d}.jpeg').bold = True
        p = cell.add_paragraph()
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # Preserve source JPEGs; lossless decoded pixels in PNG avoid uncommon
        # JPEG header layouts that python-docx's format detector rejects.
        embedded = BytesIO()
        with Image.open(ROOT / f'assets/app-screenshots/screen-{number:02d}.jpeg') as im:
            im.save(embedded, format='PNG')
        embedded.seek(0)
        p.add_run().add_picture(embedded, width=Inches(2.65))

outputs = {'ProPlay-Detailed-Research-Dossier.docx': main}
glossary = make_doc('ProPlay — F1 Beginner Glossary',
                    'Plain-English racing terms, Purple Sector explained and current versus historical terminology. '
                    'Researched 7 October 2026; primary source links included.')
add_markdown(glossary, ROOT / '01-research/f1-beginners-glossary.md', page_break=False)
outputs['ProPlay-F1-Beginner-Glossary.docx'] = glossary
private = make_doc('ProPlay — Private Role & Negotiation Guide',
                   'For your preparation only. Personal context, scope, price options, equity questions and scripts.', True)
add_markdown(private, ROOT / '04-working-agreement/role-pricing-and-negotiation-private.md')
outputs['ProPlay-Private-Role-and-Negotiation.docx'] = private
proposal = make_doc('ProPlay — Client Proposition Draft',
                    'A proposed paid discovery and possible fractional product-support arrangement. '
                    'Review before sending; nothing has been accepted or sent.')
add_markdown(proposal, ROOT / '04-working-agreement/client-proposition-draft.md')
outputs['ProPlay-Client-Proposition-Draft.docx'] = proposal

checks = []
for filename, document in outputs.items():
    path = OUT / filename
    document.save(path)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        xml = archive.read('word/document.xml').decode()
        hyperlinks = archive.read('word/_rels/document.xml.rels').decode().count('relationships/hyperlink')
        assert '<w:document' in xml
        assert '**' not in xml
        if filename == 'ProPlay-Detailed-Research-Dossier.docx':
            assert '30–35k' not in xml and 'PRIVATE WORKING DOCUMENT' not in xml
            assert len([x for x in archive.namelist() if x.startswith('word/media/')]) == 12
            assert hyperlinks > 70
    checks.append({'file': filename, 'bytes': path.stat().st_size, 'hyperlink_relationships': hyperlinks})
(OUT / 'export-verification.json').write_text(json.dumps({'date': '2026-10-07', 'documents': checks}, indent=2))
print(json.dumps(checks, indent=2))
