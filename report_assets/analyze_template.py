# -*- coding: utf-8 -*-
from docx import Document
from docx.oxml.ns import qn
from docx.shared import Pt

doc = Document(r'C:\Users\Administrator\Desktop\backend\ALjowhara_.docx')

print('=== SECTIONS', len(doc.sections))
for i, s in enumerate(doc.sections):
    print(f'section {i}: page {s.page_width.inches:.2f}x{s.page_height.inches:.2f} in')
    print(
        f'  margins LRTB: {s.left_margin.inches:.2f}, {s.right_margin.inches:.2f}, '
        f'{s.top_margin.inches:.2f}, {s.bottom_margin.inches:.2f}'
    )

print('\n=== STYLES (used)')
used = set(p.style.name for p in doc.paragraphs)
for sname in sorted(used):
    st = doc.styles[sname]
    font = st.font
    pf = st.paragraph_format
    print(f'STYLE {sname!r}')
    print(
        f'  font name={font.name} size={font.size.pt if font.size else None} '
        f'bold={font.bold} italic={font.italic}'
    )
    print(f'  color={font.color.rgb if font.color and font.color.rgb else None}')
    print(
        f'  space_before={pf.space_before.pt if pf.space_before else None} '
        f'after={pf.space_after.pt if pf.space_after else None}'
    )
    print(f'  line_spacing={pf.line_spacing} align={pf.alignment}')

print('\n=== FIRST 55 PARAS')
for i, p in enumerate(doc.paragraphs[:55]):
    t = (p.text or '').replace('\n', ' ')[:100]
    runs = []
    for r in p.runs[:3]:
        sz = r.font.size.pt if r.font.size else '-'
        runs.append(f'[{r.font.name}|{sz}|b={r.bold}]{(r.text or "")[:50]}')
    if t.strip() or runs:
        print(f'{i:03d} style={p.style.name:18s} align={str(p.alignment):16s} | {t}')
        if runs:
            print('     ', ' || '.join(runs))

print('\n=== Normal style rFonts')
st = doc.styles['Normal']
rPr = st.element.get_or_add_rPr()
rFonts = rPr.rFonts
if rFonts is not None:
    print('ascii', rFonts.get(qn('w:ascii')))
    print('hAnsi', rFonts.get(qn('w:hAnsi')))
    print('cs', rFonts.get(qn('w:cs')))
    print('eastAsia', rFonts.get(qn('w:eastAsia')))

print('\n=== Caption / Title styles exist?')
for name in ['Caption', 'Title', 'Subtitle', 'Normal', 'Heading 1', 'Heading 2', 'toc 1', 'toc 2']:
    try:
        st = doc.styles[name]
        print(name, 'OK', st.font.name, st.font.size.pt if st.font.size else None)
    except KeyError:
        print(name, 'MISSING')

print('\n=== Header/Footer text')
for i, s in enumerate(doc.sections):
    for part_name, part in [('header', s.header), ('footer', s.footer)]:
        texts = [p.text for p in part.paragraphs if p.text.strip()]
        print(i, part_name, texts[:5])
