# -*- coding: utf-8 -*-
from docx import Document
from docx.oxml.ns import qn
from docx.text.paragraph import Paragraph
from lxml import etree

doc = Document(r'C:\Users\Administrator\Desktop\backend\ALjowhara_.docx')

# Find caption-like paragraphs near images
print('=== paragraphs mentioning Figure/Table ===')
for i, p in enumerate(doc.paragraphs):
    t = p.text.strip()
    if t.startswith('Figure') or t.startswith('Table') or 'Figure' in t[:20]:
        print(i, p.style.name, repr(t[:120]))
        for r in p.runs[:2]:
            print('   run', r.font.name, r.font.size.pt if r.font.size else None, r.bold, r.text[:80])

# Theme fonts
try:
    theme = doc.part.package.part_related_by(
        'http://schemas.openxmlformats.org/officeDocument/2006/relationships/theme'
    )
except Exception as e:
    print('theme via related_by failed', e)
    theme = None

import zipfile
z = zipfile.ZipFile(r'C:\Users\Administrator\Desktop\backend\ALjowhara_.docx')
theme_xml = z.read('word/theme/theme1.xml').decode('utf-8', errors='ignore')
import re
for m in re.findall(r'typeface="([^"]+)"', theme_xml):
    pass
print('theme typefaces:', sorted(set(re.findall(r'typeface="([^"]+)"', theme_xml)))[:20])

# Check page break / section breaks count
body = doc.element.body
print('sectPr count', len(body.findall('.//' + qn('w:sectPr'))))
print('br page', theme_xml.count(''))  # noop
xml = z.read('word/document.xml').decode('utf-8', errors='ignore')
print('w:br type=page', xml.count('w:type="page"'))
print('lastRenderedPageBreak', xml.count('lastRenderedPageBreak'))

# List style ids
print('\n=== all style names containing Report/Appendix/Body/Caption/Figure ===')
for st in doc.styles:
    n = st.name or ''
    if any(k.lower() in n.lower() for k in ['report', 'appendix', 'caption', 'figure', 'body', 'toc', 'heading', 'normal']):
        print(repr(n), st.type)
