# -*- coding: utf-8 -*-
"""Add real academic/technical references to SmartCare report."""
from copy import deepcopy
from pathlib import Path
import shutil
import time

from docx import Document
from docx.oxml import OxmlElement
from docx.oxml.ns import qn

SRC = Path(r'C:\Users\Administrator\Desktop\backend\SmartCare_Project_Report_NajdDDD.docx')
TMP = Path(r'C:\Users\Administrator\Desktop\backend\SmartCare_Project_Report_NajdDDD_refs.docx')
BAK = Path(r'C:\Users\Administrator\Desktop\backend\SmartCare_Project_Report_NajdDDD_backup.docx')

REFS = [
    '[1] Pallets Projects. (2024). Flask documentation: Routing and templating. Retrieved from https://flask.palletsprojects.com/',
    '[2] OWASP Foundation. (2023). Password Storage Cheat Sheet (PBKDF2 guidance). Retrieved from https://cheatsheetseries.owasp.org/cheatsheets/Password_Storage_Cheat_Sheet.html',
    '[3] Moriarty, K., Kaliski, B., & Rusch, A. (2017). PKCS #5: Password-Based Cryptography Specification Version 2.1 (RFC 8018). IETF. https://doi.org/10.17487/RFC8018',
    '[4] SQLite Development Team. (2024). SQLite documentation. Retrieved from https://www.sqlite.org/docs.html',
    '[5] Agafonkin, V. (2024). Leaflet — an open-source JavaScript library for interactive maps. Retrieved from https://leafletjs.com/',
    '[6] OpenStreetMap Foundation. (2024). Tile usage policy. Retrieved from https://operations.osmfoundation.org/policies/tiles/',
    '[7] PlantUML. (2024). PlantUML language reference guide. Retrieved from https://plantuml.com/guide',
    '[8] Chart.js Contributors. (2024). Chart.js documentation. Retrieved from https://www.chartjs.org/docs/',
    '[9] stc. (2024). About stc — Saudi Telecom Company. Retrieved from https://www.stc.com.sa/',
    '[10] University of Hail. (2024). College of Computer Science and Engineering — Cooperative Training. Retrieved from https://www.uoh.edu.sa/',
    '[11] Bauer, S., Clark, D. D., & Lehr, W. (2010). Understanding broadband speed measurements. MIT Communications Futures Program. Retrieved from https://groups.csail.mit.edu/ana/Publications/PubPDFs/Understanding_broadband_speed_measurements.pdf',
    '[12] ITU-T. (2017). Recommendation Y.1540: Internet protocol data communication service — IP packet transfer and availability performance parameters. International Telecommunication Union.',
    '[13] Saudi Data and AI Authority (SDAIA). (2023). Personal Data Protection Law (PDPL) — Overview. Retrieved from https://sdaia.gov.sa/',
    '[14] Fielding, R. T., & Reschke, J. (Eds.). (2014). Hypertext Transfer Protocol (HTTP/1.1): Semantics and Content (RFC 7231). IETF. https://doi.org/10.17487/RFC7231',
    '[15] SmartCare AI Project. (2026). Project README: Local run, measurement protocol limits and privacy rules (internal training documentation). University of Hail / stc Cooperative Training.',
]


def make_para(doc: Document, text: str, style_name: str = 'Normal'):
    p = OxmlElement('w:p')
    pPr = OxmlElement('w:pPr')
    try:
        style_id = doc.styles[style_name].style_id
        pStyle = OxmlElement('w:pStyle')
        pStyle.set(qn('w:val'), style_id)
        pPr.append(pStyle)
    except Exception:
        pass
    spacing = OxmlElement('w:spacing')
    spacing.set(qn('w:after'), '80')
    spacing.set(qn('w:line'), '360')
    spacing.set(qn('w:lineRule'), 'auto')
    pPr.append(spacing)
    ind = OxmlElement('w:ind')
    ind.set(qn('w:left'), '0')
    ind.set(qn('w:hanging'), '360')
    pPr.append(ind)
    p.append(pPr)

    r = OxmlElement('w:r')
    rPr = OxmlElement('w:rPr')
    rFonts = OxmlElement('w:rFonts')
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')
    rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    rPr.append(rFonts)
    sz = OxmlElement('w:sz')
    sz.set(qn('w:val'), '24')
    szCs = OxmlElement('w:szCs')
    szCs.set(qn('w:val'), '24')
    rPr.append(sz)
    rPr.append(szCs)
    r.append(rPr)
    t = OxmlElement('w:t')
    t.set(qn('xml:space'), 'preserve')
    t.text = text
    r.append(t)
    p.append(r)
    return p


def main():
    shutil.copy2(SRC, TMP)
    doc = Document(str(TMP))

    ref_idx = None
    for i, p in enumerate(doc.paragraphs):
        if p.style.name.startswith('Heading') and p.text.strip() == 'References':
            ref_idx = i
            break
    if ref_idx is None:
        raise SystemExit('References heading not found')

    body_refs = []
    for i in range(ref_idx + 1, len(doc.paragraphs)):
        t = doc.paragraphs[i].text.strip()
        style = doc.paragraphs[i].style.name
        if style.startswith('Heading') or style == 'Appendix Heading' or t.startswith('Appendix A'):
            break
        body_refs.append(i)

    for i in reversed(body_refs):
        el = doc.paragraphs[i]._element
        el.getparent().remove(el)

    heading_el = doc.paragraphs[ref_idx]._element
    cursor = heading_el
    for text in REFS:
        new_p = make_para(doc, text)
        cursor.addnext(new_p)
        cursor = new_p

    doc.save(str(TMP))
    print('Wrote temp', TMP)

    # Try replace original
    try:
        if not BAK.exists():
            shutil.copy2(SRC, BAK)
        shutil.copy2(TMP, SRC)
        print('Updated original', SRC)
    except PermissionError:
        print('ORIGINAL LOCKED — saved as', TMP)
        print('Close Word and rename the _refs file, or run again.')

    # Verify
    check = SRC if SRC.exists() else TMP
    try:
        d2 = Document(str(TMP))
    except Exception:
        d2 = Document(str(check))
    printing = False
    n = 0
    for p in d2.paragraphs:
        if p.text.strip() == 'References' and p.style.name.startswith('Heading'):
            printing = True
            continue
        if printing:
            if p.style.name.startswith('Heading') or p.style.name == 'Appendix Heading':
                break
            if p.text.strip():
                n += 1
                print(p.text[:120])
    print('count', n)


if __name__ == '__main__':
    main()
