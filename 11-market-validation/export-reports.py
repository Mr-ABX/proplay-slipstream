"""Export only market validation outputs; preserve earlier project documents."""
from pathlib import Path
import ast
import json
from zipfile import ZipFile

root = Path(__file__).resolve().parent
source = root.parent / 'scripts/export-documents.py'
tree = ast.parse(source.read_text())
nodes = [n for n in tree.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)) or
         (isinstance(n, ast.Assign) and all(isinstance(x, ast.Name) and x.id in {'LINK_RE', 'TOKENS'} for x in n.targets))]
helpers = {}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(source), 'exec'), helpers)
outputs = [
    ('Formula-Fam-Market-Decision-Brief.docx', 'Formula Fam — Market Decision Brief', ['01-market-decision-brief.md']),
    ('ProPlay-Market-Research-and-Strategy.docx', 'ProPlay — Market Research and Strategy',
     ['00-refined-research-brief.md', 'market-and-app-demand.md', 'adjacent-revenue-markets.md', 'strategy-and-decision-gates.md']),
]
checks = []
for filename, title, inputs in outputs:
    doc = helpers['make_doc'](title, '8 October 2026 · Public research and proposed decisions', False)
    for index, name in enumerate(inputs):
        helpers['add_markdown'](doc, root / name, page_break=index > 0)
    for section in doc.sections:
        for paragraph in section.footer.paragraphs:
            for run in paragraph.runs:
                run.text = run.text.replace('7 October 2026', '8 October 2026')
    doc.core_properties.subject = 'Market validation — 8 October 2026'
    path = root / filename
    doc.save(path)
    with ZipFile(path) as z:
        assert z.testzip() is None
        assert '**' not in z.read('word/document.xml').decode()
    checks.append({'file': filename, 'words': sum(len((root / name).read_text().split()) for name in inputs), 'bytes': path.stat().st_size})
(root / 'export-verification.json').write_text(json.dumps(checks, indent=2))
print(json.dumps(checks, indent=2))
