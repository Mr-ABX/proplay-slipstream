"""Export only the new short meeting pack; preserve original files/exports."""
from pathlib import Path
import ast
import json
from zipfile import ZipFile

PACK = Path(__file__).resolve().parent
helper_path = PACK.parent / 'scripts/export-documents.py'
tree = ast.parse(helper_path.read_text())
# Reuse formatting functions without running the original export routine.
safe_nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef))
              or (isinstance(n, ast.Assign) and all(isinstance(t, ast.Name) and t.id in
                  {'LINK_RE', 'TOKENS'} for t in n.targets))]
helpers = {}
exec(compile(ast.Module(body=safe_nodes, type_ignores=[]), str(helper_path), 'exec'), helpers)

files = [
    ('01-client-roadmap.md', '01-Client-Roadmap.docx', 'Formula Fam — Focused Roadmap', False),
    ('02-private-role-fees-and-tools.md', '02-PRIVATE-Role-Fees-and-Tools.docx', 'Your Private Role, Fees & Tools Guide', True),
    ('03-meeting-agenda-and-research-notes.md', '03-Meeting-Agenda-and-Research.docx', 'Meeting Agenda & Research Notes', False),
]
checks = []
for source_name, output_name, title, private in files:
    source = PACK / source_name
    doc = helpers['make_doc'](title, '8 October 2026 · Discussion draft · Short meeting pack', private)
    helpers['add_markdown'](doc, source, page_break=False)
    doc.core_properties.subject = 'ProPlay short meeting pack — 8 October 2026'
    for section in doc.sections:
        for paragraph in section.footer.paragraphs:
            for run in paragraph.runs:
                run.text = run.text.replace('7 October 2026', '8 October 2026')
    # Repeat table headers and keep simple rows together where possible.
    for table in doc.tables:
        for row in table.rows:
            trpr = row._tr.get_or_add_trPr()
            trpr.append(helpers['OxmlElement']('w:cantSplit'))
    path = PACK / output_name
    doc.save(path)
    with ZipFile(path) as archive:
        assert archive.testzip() is None
        xml = archive.read('word/document.xml').decode()
        assert '**' not in xml
        if source_name == '01-client-roadmap.md':
            assert '£150' not in xml and 'PRIVATE' not in xml and '30–35k' not in xml
        for f in archive.namelist():
            if f.startswith('word/footer') and f.endswith('.xml'):
                assert '7 October 2026' not in archive.read(f).decode()
    checks.append({'source': source_name, 'output': output_name,
                   'source_words': len(source.read_text().split()), 'bytes': path.stat().st_size})
(PACK / 'export-verification.json').write_text(json.dumps(checks, indent=2))
print(json.dumps(checks, indent=2))
