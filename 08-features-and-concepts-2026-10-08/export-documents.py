from pathlib import Path
import ast
from zipfile import ZipFile

p = Path(__file__).resolve().parent
s = p.parent / 'scripts/export-documents.py'
t = ast.parse(s.read_text())
nodes = [n for n in t.body if isinstance(n, (ast.Import, ast.ImportFrom, ast.FunctionDef)) or
         (isinstance(n, ast.Assign) and all(isinstance(x, ast.Name) and x.id in {'LINK_RE', 'TOKENS'} for x in n.targets))]
h = {}
exec(compile(ast.Module(body=nodes, type_ignores=[]), str(s), 'exec'), h)
for stem, title, private in [
    ('01-feature-decisions', 'Formula Fam — Feature Decisions', False),
    ('02-PRIVATE-role-and-equity-scripts', 'Your Role and Equity Conversation', True),
    ('03-check-of-other-agent-notes', 'Corrections to the Pasted AI Advice', False),
]:
    d = h['make_doc'](title, '8 October 2026 · Discussion draft', private)
    h['add_markdown'](d, p / (stem + '.md'), page_break=False)
    for sec in d.sections:
        for para in sec.footer.paragraphs:
            for run in para.runs:
                run.text = run.text.replace('7 October 2026', '8 October 2026')
    d.core_properties.subject = 'ProPlay feature and design pack — 8 October 2026'
    d.save(p / (stem + '.docx'))
    with ZipFile(p / (stem + '.docx')) as z:
        assert z.testzip() is None
    print(stem, len((p / (stem + '.md')).read_text().split()), 'words; DOCX verified')
