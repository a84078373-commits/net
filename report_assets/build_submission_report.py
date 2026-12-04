# -*- coding: utf-8 -*-
"""Build submission-ready SmartCare report matching ALjowhara_.docx formatting."""
from __future__ import annotations

import shutil
import time
from pathlib import Path

from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH, WD_LINE_SPACING, WD_BREAK
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn, nsmap
from docx.shared import Cm, Inches, Pt, RGBColor
from docx.text.paragraph import Paragraph

ROOT = Path(r'C:\Users\Administrator\Desktop\backend')
TEMPLATE = ROOT / 'ALjowhara_.docx'
FIG = ROOT / 'report_assets' / 'figures'
OUT = ROOT / 'SmartCare_Project_Report_Najd.docx'
OUT_FINAL = ROOT / 'SmartCare_Project_Report_Najd_FINAL.docx'

STUDENT = 'Najd Salem ALshammari'
SID = '202310875'
EMPLOYER = 'stc'
ADVISOR = 'Sabiha Begum'
PROJECT = 'SmartCare AI — Internet Quality Measurement Platform'
PROJECT_AR = 'منصة SmartCare AI لقياس جودة الإنترنت وخرائط التغطية'


def clear_body(doc: Document) -> None:
    body = doc.element.body
    for child in list(body):
        if child.tag != qn('w:sectPr'):
            body.remove(child)


def set_run_times(run, size=None, bold=None):
    run.font.name = 'Times New Roman'
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), 'Times New Roman')
    rFonts.set(qn('w:hAnsi'), 'Times New Roman')
    rFonts.set(qn('w:cs'), 'Times New Roman')
    rFonts.set(qn('w:eastAsia'), 'Times New Roman')
    if size is not None:
        run.font.size = Pt(size)
    if bold is not None:
        run.bold = bold


def add_p(doc, text='', style='Normal', center=False, justify=False, bold=None, size=None, space_after=None):
    p = doc.add_paragraph(style=style)
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    elif justify:
        p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    if text:
        run = p.add_run(text)
        set_run_times(run, size=size, bold=bold)
    if space_after is not None:
        p.paragraph_format.space_after = Pt(space_after)
    return p


def add_h1(doc, text):
    p = doc.add_paragraph(text, style='Heading 1')
    for r in p.runs:
        set_run_times(r, size=16, bold=True)
    return p


def add_h2(doc, text):
    p = doc.add_paragraph(text, style='Heading 2')
    for r in p.runs:
        set_run_times(r, size=14, bold=True)
    return p


def add_appendix_h(doc, text):
    try:
        p = doc.add_paragraph(text, style='Appendix Heading')
    except KeyError:
        p = doc.add_paragraph(text, style='Heading 1')
    for r in p.runs:
        set_run_times(r, size=16, bold=True)
    return p


def add_body(doc, text):
    try:
        p = doc.add_paragraph(style='Report Body')
    except KeyError:
        p = doc.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.JUSTIFY
    run = p.add_run(text)
    set_run_times(run, size=12)
    p.paragraph_format.line_spacing = 1.5
    p.paragraph_format.space_after = Pt(4)
    return p


def add_bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(style='Normal')
        p.paragraph_format.left_indent = Cm(0.75)
        p.paragraph_format.line_spacing = 1.5
        p.paragraph_format.space_after = Pt(2)
        run = p.add_run('•  ' + it)
        set_run_times(run, size=12)


def page_break(doc):
    p = doc.add_paragraph()
    run = p.add_run()
    run.add_break(WD_BREAK.PAGE)


def add_toc_field(doc, title='Table of Contents', instr='TOC \\o "1-3" \\h \\z \\u'):
    add_h1(doc, title)
    p = doc.add_paragraph()
    run = p.add_run()
    fld_begin = OxmlElement('w:fldChar')
    fld_begin.set(qn('w:fldCharType'), 'begin')

    instr_el = OxmlElement('w:instrText')
    instr_el.set(qn('xml:space'), 'preserve')
    instr_el.text = instr

    fld_sep = OxmlElement('w:fldChar')
    fld_sep.set(qn('w:fldCharType'), 'separate')

    placeholder = OxmlElement('w:t')
    placeholder.text = 'Right-click and Update Field in Word if needed.'

    fld_end = OxmlElement('w:fldChar')
    fld_end.set(qn('w:fldCharType'), 'end')

    run._r.append(fld_begin)
    run2 = p.add_run()
    run2._r.append(instr_el)
    run3 = p.add_run()
    run3._r.append(fld_sep)
    run4 = p.add_run()
    run4._r.append(placeholder)
    run5 = p.add_run()
    run5._r.append(fld_end)
    return p


def _append_seq_field(paragraph, label: str, fallback_number: int):
    """Insert a SEQ field so Word List of Figures/Tables can collect captions."""
    run = paragraph.add_run()
    fld_begin = OxmlElement('w:fldChar')
    fld_begin.set(qn('w:fldCharType'), 'begin')
    run._r.append(fld_begin)

    run_i = paragraph.add_run()
    instr = OxmlElement('w:instrText')
    instr.set(qn('xml:space'), 'preserve')
    instr.text = f' SEQ {label} \\* ARABIC '
    run_i._r.append(instr)

    run_s = paragraph.add_run()
    fld_sep = OxmlElement('w:fldChar')
    fld_sep.set(qn('w:fldCharType'), 'separate')
    run_s._r.append(fld_sep)

    run_n = paragraph.add_run(str(fallback_number))
    set_run_times(run_n, size=12)

    run_e = paragraph.add_run()
    fld_end = OxmlElement('w:fldChar')
    fld_end.set(qn('w:fldCharType'), 'end')
    run_e._r.append(fld_end)


def add_caption(doc, kind, number, text):
    """Caption using template style تسمية توضيحية2 when available."""
    style_name = 'تسمية توضيحية2'
    try:
        p = doc.add_paragraph(style=style_name)
    except KeyError:
        p = doc.add_paragraph(style='Normal')
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    p.paragraph_format.space_before = Pt(6)
    p.paragraph_format.space_after = Pt(10)

    label = 'Figure' if kind.lower().startswith('fig') else 'Table'
    r0 = p.add_run(f'{label} ')
    set_run_times(r0, size=12)
    _append_seq_field(p, label, number)
    r1 = p.add_run(f': {text}')
    set_run_times(r1, size=12)
    return p


def add_figure(doc, filename, number, caption, width=5.8):
    path = FIG / filename
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    if path.exists():
        run = p.add_run()
        run.add_picture(str(path), width=Inches(width))
    else:
        run = p.add_run(f'[Missing: {filename}]')
        set_run_times(run, size=11, bold=True)
    add_caption(doc, 'Figure', number, caption)


def shade_cell(cell, fill='D9D9D9'):
    tc = cell._tc
    tcPr = tc.get_or_add_tcPr()
    shd = OxmlElement('w:shd')
    shd.set(qn('w:val'), 'clear')
    shd.set(qn('w:color'), 'auto')
    shd.set(qn('w:fill'), fill)
    tcPr.append(shd)


def add_table(doc, number, caption, headers, rows):
    add_caption(doc, 'Table', number, caption)
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    try:
        t.style = 'Plain Table 1'
    except KeyError:
        t.style = 'Normal Table'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        r = p.add_run(h)
        set_run_times(r, size=10, bold=True)
        shade_cell(cell, 'E7E6E6')
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = t.rows[ri + 1].cells[ci]
            cell.text = ''
            p = cell.paragraphs[0]
            r = p.add_run(str(val))
            set_run_times(r, size=9)
    doc.add_paragraph()
    return t


def add_code(doc, title_number, title, code):
    add_h2(doc, title)
    add_caption(doc, 'Figure', title_number, title)
    try:
        p = doc.add_paragraph(style='Report Code')
    except KeyError:
        p = doc.add_paragraph(style='Normal')
    run = p.add_run(code)
    set_run_times(run, size=9)
    run.font.name = 'Consolas'
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), 'Consolas')
    rFonts.set(qn('w:hAnsi'), 'Consolas')
    p.paragraph_format.line_spacing = 1.15


def setup_sections(doc: Document):
    # Match template section 0/1 margins (A4)
    for i, section in enumerate(doc.sections):
        section.page_width = Cm(21.0)
        section.page_height = Cm(29.7)
        if i == 0:
            # cover-like
            section.left_margin = Cm(3.0)
            section.right_margin = Cm(2.0)
            section.top_margin = Cm(2.54)
            section.bottom_margin = Cm(2.54)
        else:
            section.left_margin = Cm(3.0)
            section.right_margin = Cm(2.0)
            section.top_margin = Cm(2.54)
            section.bottom_margin = Cm(2.54)

        footer = section.footer
        footer.is_linked_to_previous = False
        # clear footer
        for p in footer.paragraphs:
            p.clear()
        fp = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
        fp.alignment = WD_ALIGN_PARAGRAPH.CENTER
        # PAGE field
        run = fp.add_run()
        fld_begin = OxmlElement('w:fldChar')
        fld_begin.set(qn('w:fldCharType'), 'begin')
        run._r.append(fld_begin)
        run2 = fp.add_run()
        instr = OxmlElement('w:instrText')
        instr.set(qn('xml:space'), 'preserve')
        instr.text = ' PAGE '
        run2._r.append(instr)
        run3 = fp.add_run()
        fld_sep = OxmlElement('w:fldChar')
        fld_sep.set(qn('w:fldCharType'), 'separate')
        run3._r.append(fld_sep)
        run4 = fp.add_run('1')
        set_run_times(run4, size=12)
        run5 = fp.add_run()
        fld_end = OxmlElement('w:fldChar')
        fld_end.set(qn('w:fldCharType'), 'end')
        run5._r.append(fld_end)


def build_cover(doc):
    # University logos (template style) + training organization stc logo
    p = doc.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    for logo, width in [('cover_logo_0.png', 1.15), ('cover_logo_1.png', 1.15)]:
        path = FIG / logo
        if path.exists():
            run = p.add_run()
            run.add_picture(str(path), width=Inches(width))
            p.add_run('   ')
    p.paragraph_format.space_after = Pt(4)

    # stc training organization logo (user-provided)
    stc = FIG / 'cover_stc_logo.png'
    if stc.exists():
        p2 = doc.add_paragraph()
        p2.alignment = WD_ALIGN_PARAGRAPH.CENTER
        run = p2.add_run()
        run.add_picture(str(stc), width=Inches(1.55))
        p2.paragraph_format.space_after = Pt(2)
        add_p(doc, 'Training Organization Logo — stc', center=True, size=10, space_after=8)

    add_p(doc, 'University Of Hail', style='Front Heading', center=True, bold=True, size=16, space_after=0)
    add_p(doc, 'College of Computer Science and Engineering', style='Front Heading', center=True, bold=True, size=16, space_after=0)
    add_p(doc, 'Department of Computer Science', style='Front Heading', center=True, bold=True, size=16, space_after=10)

    add_p(doc, 'Project Title:', center=True, bold=True, size=26, space_after=4)
    add_p(doc, PROJECT, center=True, bold=True, size=22, space_after=2)
    add_p(doc, PROJECT_AR, center=True, bold=True, size=14, space_after=12)

    add_p(doc, f'Training Organization: {EMPLOYER} (Hail)', center=True, bold=True, size=14, space_after=8)
    add_p(doc, 'Under Supervision of Academic Advisor:', center=True, bold=True, size=20, space_after=0)
    add_p(doc, ADVISOR, center=True, bold=True, size=20, space_after=14)

    add_p(doc, 'Submitted by:', center=True, bold=True, size=18, space_after=0)
    add_p(doc, STUDENT, center=True, bold=True, size=18, space_after=0)
    add_p(doc, f'Student ID: {SID}', center=True, bold=True, size=18, space_after=0)
    page_break(doc)


def build_document():
    shutil.copy2(TEMPLATE, OUT)
    doc = Document(str(OUT))
    clear_body(doc)
    setup_sections(doc)
    build_cover(doc)

    # Front matter with live TOC fields
    add_toc_field(doc, 'Table of Contents', 'TOC \\o "1-3" \\h \\z \\u')
    page_break(doc)

    add_h1(doc, 'List of Figures')
    p = doc.add_paragraph()
    run = p.add_run()
    for kind, txt in [
        ('begin', None),
        ('instr', 'TOC \\h \\z \\c "Figure"'),
        ('separate', None),
        ('text', 'Updating list of figures...'),
        ('end', None),
    ]:
        if kind == 'begin':
            el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'begin'); run._r.append(el)
        elif kind == 'instr':
            r = p.add_run(); el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = txt; r._r.append(el)
        elif kind == 'separate':
            r = p.add_run(); el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'separate'); r._r.append(el)
        elif kind == 'text':
            r = p.add_run(txt); set_run_times(r, size=12)
        elif kind == 'end':
            r = p.add_run(); el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'end'); r._r.append(el)
    page_break(doc)

    add_h1(doc, 'List of Tables')
    p = doc.add_paragraph()
    run = p.add_run()
    el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'begin'); run._r.append(el)
    r = p.add_run(); el = OxmlElement('w:instrText'); el.set(qn('xml:space'), 'preserve'); el.text = 'TOC \\h \\z \\c "Table"'; r._r.append(el)
    r = p.add_run(); el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'separate'); r._r.append(el)
    r = p.add_run('Updating list of tables...'); set_run_times(r, size=12)
    r = p.add_run(); el = OxmlElement('w:fldChar'); el.set(qn('w:fldCharType'), 'end'); r._r.append(el)
    page_break(doc)

    add_h1(doc, 'List of Appendices')
    add_bullets(doc, [
        'Appendix A  Source Evidence Register',
        'Appendix B  Quality Classification Example',
        'Appendix C  Diagram Source Notes',
        'Appendix D  Selected Implementation Code',
    ])
    page_break(doc)

    # Abstract
    add_h1(doc, 'Abstract')
    add_body(
        doc,
        'SmartCare AI is a bilingual web application for measuring real network speed, mapping coverage '
        'quality across geographic cells in Hail, and supporting operator views such as predictive outage '
        'radar and digital-twin simulation. The implementation uses Python (Flask), SQLite, HTML, CSS, '
        'JavaScript and Leaflet maps. Users register or sign in, run an explicit speed test against the '
        'server, save privacy-preserving measurements, and inspect personal status and public heatmaps. '
        'Admin roles unlock radar, digital twin and configuration panels. Quality classes are derived from '
        'configurable thresholds in quality.json rather than a black-box machine-learning model.',
    )
    add_body(
        doc,
        'This report documents the supplied source code, database relationships, navigation, measurement '
        f'protocol and observed interfaces. Training evidence from {EMPLOYER} in Hail is included. The '
        'review identifies useful measures (PBKDF2 passwords, hashed sessions, cell rounding, retention) '
        'and remaining gates before operational deployment (public HTTPS WAN validation, stronger anti-abuse, '
        'security review). No certified telecom KPI compliance or nationwide launch is claimed.',
    )
    page_break(doc)

    # CHAPTER 1
    add_h1(doc, 'CHAPTER 1 INTRODUCTION AND PROJECT CONTEXT')
    add_h2(doc, '1.0 Introduction')
    add_body(
        doc,
        'Internet quality varies by location, time and load. Citizens need a transparent way to measure '
        'download, upload and HTTP latency; operators need aggregated views without exposing exact home '
        'coordinates. SmartCare AI addresses this learning and demonstration problem through a centralized '
        'web interface that connects measurement, storage, heatmap aggregation and admin operational tools. '
        'Its output supports awareness and planning discussions; it does not replace official regulatory '
        'measurement campaigns.',
    )

    add_h2(doc, '1.1 Training Organization stc')
    add_body(
        doc,
        'The cooperative training organization is stc (Saudi Telecom Company). The Hail site provided a '
        'professional environment with modern meeting rooms, collaborative sessions and brand-aligned '
        'facilities. During training, the intern attended team meetings and digital-product briefings '
        '(including sessions such as stc Share & Save and certificate workflow presentations). SmartCare AI '
        'uses stc visual identity in the web interface as a training prototype for network-quality awareness. '
        'The report documents the prototype rather than claiming an official production deployment.',
    )
    add_h2(doc, 'stc Training Site')
    add_figure(doc, 'fig01_stc_building.jpg', 1, 'stc training site — Hail building exterior', width=5.6)
    add_figure(doc, 'fig02_stc_meeting_room.jpg', 2, 'stc meeting room (Hail) — certificate steps session', width=5.6)

    add_h2(doc, '1.2 Project Vision and Mission')
    add_body(
        doc,
        'Vision: clearer local visibility of network quality for Hail through citizen measurements and '
        'aggregated maps. Mission in this version: connect demonstration and real local measurements with '
        'an explainable classification engine and a usable bilingual interface. A future operational version '
        'would require validated WAN deployment, controlled workflows and independent evaluation.',
    )

    add_h2(doc, '1.3 Main Objectives')
    add_bullets(doc, [
        'Provide a consolidated bilingual web view of network status and coverage quality.',
        'Link authenticated measurements to privacy-preserving geographic cells.',
        'Rank and classify quality using explicit thresholds (download, upload, latency).',
        'Generate operator-oriented radar and digital-twin views for admins.',
        'Summarize KPIs, trends and heatmap layers for planning discussions.',
        'Document architecture, pages, APIs and training evidence for coop evaluation.',
    ])

    add_h2(doc, '1.4 Review Method and Evidence Boundaries')
    add_body(
        doc,
        'The analysis covers application source areas: flask_app.py routes, core helpers, templates, static '
        'assets, i18n, WhatsApp/Green API helpers, twin helpers, quality.json and README. Static code review '
        'establishes implemented behavior. Local browser captures establish that documented pages open in the '
        'reviewed environment. The review does not establish production security certification, predictive '
        'validity of outage scores, or high-load performance.',
    )
    page_break(doc)

    # CHAPTER 2
    add_h1(doc, 'CHAPTER 2 TASKS RESPONSIBILITIES AND CHALLENGES')
    add_h2(doc, '2.1 Analysis and Documentation Tasks')
    add_bullets(doc, [
        'Examined project structure and traced data from SQLite to interfaces.',
        'Modeled architecture, use cases, ER relationships, sequences and navigation.',
        'Captured Arabic and English interface figures from the running web application.',
        'Collected workplace evidence photos from stc Hail meetings and building exterior.',
        'Prepared monthly coop reports (MR1–MR4) and this final report and presentation.',
    ])
    add_h2(doc, '2.2 System Responsibilities')
    add_body(
        doc,
        'SmartCare is responsible for account lifecycle, measurement sessions, heatmap aggregation, '
        'language switching, and role-gated admin pages. The speed subsystem validates session tokens, '
        'transfer sizes and timing consistency before accepting a published measurement. Aggregation never '
        'returns raw individual GPS points publicly; only cell indices and statistics are exposed.',
    )
    add_h2(doc, '2.3 Challenges and Observed Limitations')
    add_bullets(doc, [
        'Localhost speed tests measure the path to the development machine, not public internet capacity.',
        'True WAN measurement requires a public HTTPS origin with SMARTCARE_SPEED_ENABLED=1.',
        'Client timing can be manipulated; server checks are consistency checks, not hardware attestation.',
        'Jitter and packet loss fields exist but are not actively measured in the current protocol.',
        'AI analysis is assistive and depends on configured Gemini availability.',
    ])
    add_h2(doc, '2.4 Technical Skills Demonstrated by the Project')
    add_bullets(doc, [
        'Python Flask routing, Jinja templates, REST JSON APIs and SQLite persistence.',
        'Authentication (PBKDF2), hashed sessions, admin authorization gates.',
        'Front-end: responsive CSS, JavaScript fetch clients, Chart.js and Leaflet maps.',
        'Geospatial cell aggregation, privacy thresholds and retention cleanup.',
        'Bilingual i18n (Arabic RTL / English LTR) and WhatsApp OTP integration hooks.',
        'Technical documentation, UML-style diagrams and evidence-based reporting.',
    ])
    page_break(doc)

    # CHAPTER 3
    add_h1(doc, 'CHAPTER 3 APPLICATION OVERVIEW')
    add_h2(doc, '3.1 Problem Statement and Motivation')
    add_body(
        doc,
        'Isolated speed-test numbers do not explain neighborhood coverage. The main challenges are combining '
        'measurement evidence with location privacy, comparing quality across cells, identifying weak areas, '
        'supporting operator awareness (radar/twin), and presenting results in one clear bilingual interface.',
    )
    add_h2(doc, '3.2 Project Overview')
    add_body(
        doc,
        'SmartCare AI is a Flask server-rendered application with JSON APIs for web and mobile clients. It '
        'includes a dashboard home, login, network status with speed test, heatmap analysis, help, and '
        'admin-only radar/twin/settings. Shared modules provide database access, quality classification, '
        'translations and optional WhatsApp/AI integrations.',
    )
    add_h2(doc, '3.3 Scope and Project Objectives')
    add_body(
        doc,
        'Implemented scope supports authentication, on-demand measurement, personal history, public heatmap '
        'after privacy gates, complaints/alerts data model, and admin operational views. Out of scope for this '
        'training version: certified regulatory reporting, automatic background testing, and multi-worker '
        'distributed rate limiting without an external store such as Redis.',
    )
    add_h2(doc, '3.4 Project Phases and Solution Methodology')
    add_body(
        doc,
        'Documentation work is organized into analysis, design, implementation review and verification. '
        'Analysis maps features to source evidence. Design translates structure into diagrams. Implementation '
        'review explains pages and queries. Verification combines local page captures with code-based checks '
        'and an acceptance matrix.',
    )

    add_h2(doc, '3.5 Development Environment and Modules')
    add_table(
        doc, 1, 'Implementation environment and modules',
        ['Component', 'Responsibility'],
        [
            ['Flask (flask_app.py)', 'HTTP routes, pages, APIs, auth, speed, heatmap, admin'],
            ['core.py', 'Settings, SQLite helpers, cell math, quality classification'],
            ['i18n.py', 'Arabic source strings and English dictionary'],
            ['green_api.py', 'WhatsApp code send/verify integration'],
            ['twin.py', 'Digital twin simulation helpers'],
            ['templates/*.html', 'Home, login, status, map, radar, twin, admin, help'],
            ['static/css|js|img', 'UI styling, client logic, stc logos'],
            ['SQLite', 'users, sessions, measurements, complaints, alerts, settings'],
            ['Leaflet / Chart.js', 'Map polygons and dashboard charts'],
            ['quality.json', 'Thresholds for download/upload/latency classes'],
        ],
    )

    add_h1(doc, '3.6 Phase 1 Analysis')
    add_h2(doc, '3.6.1 Stakeholders and Roles')
    add_body(
        doc,
        'Intended user groups are citizens (measure and view maps), admins/operators (radar, twin, settings), '
        'and the coop intern/faculty for documentation. The code stores is_admin and gates admin routes.',
    )
    add_h2(doc, '3.6.2 Functional Requirements')
    add_table(
        doc, 2, 'Functional requirements derived from implemented behavior',
        ['ID', 'Requirement', 'Evidence'],
        [
            ['FR01', 'Sign in / register / logout', '/login, /logout, /api/auth/*'],
            ['FR02', 'WhatsApp verification flow', '/api/auth/whatsapp/*'],
            ['FR03', 'Language switch AR/EN', '/lang/<code>, cookie lang'],
            ['FR04', 'Dashboard KPIs and trends', '/ , /api/dashboard/summary'],
            ['FR05', 'Speed test session', '/status, /api/speed/*'],
            ['FR06', 'Save and list measurements', 'POST /api/network-tests, /mine'],
            ['FR07', 'Public heatmap and stats', '/map, /api/network-heatmap'],
            ['FR08', 'Outage radar (admin)', '/radar, /api/outage-radar'],
            ['FR09', 'Digital twin (admin)', '/twin, /api/digital-twin*'],
            ['FR10', 'Admin panel', '/admin, /api/admin/*'],
            ['FR11', 'Help / guidance', '/help'],
            ['FR12', 'Complaints / alert subscriptions', '/api/complaints, alert-subscriptions'],
        ],
    )
    add_h2(doc, '3.6.3 Quality Requirements and Scope')
    add_bullets(doc, [
        'Privacy: round location to 0.01° cells; suppress sparse public cells.',
        'Security: PBKDF2-HMAC-SHA256 passwords; store session token hashes only.',
        'Usability: Arabic RTL default with English LTR switch.',
        'Integrity: validate speed-session sizes/timings before accepting measurements.',
        'Retention: cleanup of old measurements/complaints while server runs (~90 days guidance).',
    ])

    add_h1(doc, '3.7 Phase 2 Design')
    add_body(
        doc,
        'Design diagrams in this chapter were modelled in PlantUML and rendered to PNG for the report. '
        'Editable .puml sources are listed in Appendix C so the figures can be regenerated after system changes.',
    )
    add_h2(doc, '3.7.1 System Architecture')
    add_body(
        doc,
        'Browser clients call Flask pages and APIs. Authenticated requests carry session cookies or bearer '
        'tokens. Speed tests allocate a short-lived test session; the client performs ping/download/upload; '
        'the server validates totals before accepting a measurement. Heatmap queries aggregate cells '
        'server-side. Admin pages are gated by is_admin checks.',
    )
    add_figure(doc, 'fig03_architecture.png', 3, 'System Architecture')

    add_h1(doc, '3.7.2 Use Case Diagram')
    add_body(doc, 'Citizen actors register/login, run tests, view status/maps and switch language. Admin actors access radar, twin and settings. The system actor enforces aggregation and privacy gates.')
    add_figure(doc, 'fig04_usecase.png', 4, 'Use Case Diagram')

    add_h1(doc, '3.7.3 Database Entity Relationship Diagram')
    add_body(doc, 'Core entities are users, auth_sessions, network_measurements, service_complaints, alert_subscriptions, app_settings and whatsapp_otps.')
    add_figure(doc, 'fig05_er.png', 5, 'Database Entity Relationship Diagram')

    add_h1(doc, '3.7.4 Speed Test and Save Measurement Sequence')
    add_body(doc, 'The measurement sequence starts on /status, creates a speed session, transfers data, then posts a validated network-test record.')
    add_figure(doc, 'fig06_speed_sequence.png', 6, 'Speed Test and Save Measurement Sequence')

    add_h1(doc, '3.7.5 Heatmap Aggregation and Privacy Workflow')
    add_body(doc, 'Raw measurements are rounded into cells, aggregated, filtered by privacy thresholds, then published as colored polygons or suppressed when insufficient.')
    add_figure(doc, 'fig07_heatmap_workflow.png', 7, 'Heatmap Aggregation and Privacy Workflow')

    add_h1(doc, '3.7.6 Navigation Map')
    add_figure(doc, 'fig08_navigation.png', 8, 'Navigation Map')

    add_h1(doc, '3.7.7 Data Dictionary and Integrity Rules')
    add_table(
        doc, 3, 'Database entities and important constraints',
        ['Entity', 'Key fields', 'Integrity notes'],
        [
            ['users', 'id, phone, salt, password_hash, is_admin', 'phone UNIQUE; PBKDF2 iterations stored'],
            ['auth_sessions', 'token_hash, user_id, expires', 'token hash only; cascade on user delete'],
            ['network_measurements', 'download/upload/ping, cell_y/x, session_id', 'UNIQUE(user,cell,hour_bucket); session_id UNIQUE'],
            ['service_complaints', 'user_id, cell, category, severity', 'indexed by geo/time'],
            ['alert_subscriptions', 'user_id, cell, channel, active', 'UNIQUE(user,cell,channel)'],
            ['whatsapp_otps', 'phone, code_hash, expires_at', 'hashed codes; attempt limits'],
            ['app_settings', 'key, value', 'runtime admin configuration'],
        ],
    )

    add_h1(doc, '3.7.8 Quality Calculation and Interpretation')
    add_body(doc, 'Classification uses explicit thresholds from quality.json. Download/upload use ascending bands; HTTP latency uses descending bands.')
    add_table(
        doc, 4, 'Quality thresholds and interpretation',
        ['Metric', 'Very poor', 'Poor', 'Moderate', 'Good'],
        [
            ['Download Mbps', '< 5', '5 to < 15', '15 to < 50', '≥ 50'],
            ['Upload Mbps', '< 1', '1 to < 3', '3 to < 10', '≥ 10'],
            ['HTTP latency ms', '> 200', '100–200', '50–100', '≤ 50'],
        ],
    )
    add_figure(doc, 'fig_quality_classes.png', 9, 'Quality Classes Chart (Download)', width=5.2)

    add_h1(doc, '3.8 Phase 3 Implementation and Testing')
    add_h2(doc, '3.8.1 Authentication and Language Handling')
    add_body(
        doc,
        'Login and register forms post to /login. Passwords are hashed with PBKDF2-HMAC-SHA256. Sessions are '
        'long-lived until logout in the web UI. Language is selected via /lang/en or /lang/ar and stored in a '
        'cookie; templates render RTL or LTR accordingly through i18n helpers.',
    )
    add_h2(doc, '3.8.2 Interface Implementation')
    add_body(doc, 'The following figures document the implemented SmartCare interfaces captured from the running system.')

    add_h1(doc, 'Home and Landing Page')
    add_body(doc, 'The home dashboard shows KPI cards, a live heatmap preview for Hail, download-quality distribution, performance indicators and trend charts.')
    add_figure(doc, 'fig09_home.png', 10, 'Home and Landing Page', width=6.0)

    add_h1(doc, 'Authentication Page')
    add_body(doc, 'The login page uses stc branding and supports phone + password authentication, country code selection, and registration modes.')
    add_figure(doc, 'fig10_login.png', 11, 'Authentication Page', width=5.5)

    add_h1(doc, 'My Network Status')
    add_body(doc, 'The status page hosts personal network summary, speed-test controls and AI-assist sections for logged-in users.')
    add_figure(doc, 'fig11_status.png', 12, 'My Network Status Page', width=6.0)

    add_h1(doc, 'Network Analysis Map')
    add_body(doc, 'The map page renders Leaflet cell polygons colored by metric class, with filters for time window and thresholds.')
    add_figure(doc, 'fig12_map.png', 13, 'Network Analysis / Heatmap Page', width=6.0)

    add_h1(doc, 'Help Page')
    add_figure(doc, 'fig13_help.png', 14, 'Help Page', width=5.8)

    add_h1(doc, 'Outage Radar')
    add_body(doc, 'Admin radar presents cell risk markers, operations-room alerts and a 24-hour risk/response chart.')
    add_figure(doc, 'fig14_radar.png', 15, 'Outage Radar (Admin)', width=6.0)

    add_h1(doc, 'Digital Twin')
    add_body(doc, 'The twin page supports what-if simulation views for planning demos, separate from live citizen measurements.')
    add_figure(doc, 'fig15_twin.png', 16, 'Digital Twin (Admin)', width=6.0)

    add_h1(doc, 'Admin Settings')
    add_figure(doc, 'fig16_admin.png', 17, 'Admin Settings Panel', width=5.8)

    add_h1(doc, '3.8.3 Testing Methodology')
    add_table(
        doc, 5, 'Verification coverage and acceptance criteria',
        ['Area', 'Method', 'Acceptance'],
        [
            ['Page open', 'Local browser capture of each route', 'Page renders without server error'],
            ['Auth', 'Login with demo/admin accounts', 'Session established; logout clears access'],
            ['Admin gate', 'Non-admin vs admin on /radar,/twin,/admin', '403 denied vs full UI'],
            ['i18n', 'Switch /lang/en and /lang/ar', 'Labels and direction change'],
            ['Speed API', 'Create session when enabled', 'Session token returned; disabled mode rejected'],
            ['Heatmap', 'Open /map with seeded measurements', 'Polygons/KPIs visible when data exists'],
            ['Privacy', 'Code review of aggregation thresholds', 'Sparse cells suppressed per rules'],
            ['WAN launch', 'Not completed in training lab', 'Remaining gate: public HTTPS validation'],
        ],
    )
    add_h2(doc, '3.8.4 Observed Results and Limitations')
    add_body(
        doc,
        'In the reviewed local environment the dashboard displayed seeded measurements, heatmap layers, and '
        'admin radar/twin screens after admin login. Limitations remain: localhost results are not '
        'public-internet capacity proofs; outage scores are heuristic; AI text is assistive; field trials on '
        'real devices over WAN HTTPS are still required before any operational claim.',
    )
    page_break(doc)

    # CHAPTER 4
    add_h1(doc, 'CHAPTER 4 CONCLUSIONS')
    add_h2(doc, '4.1 Conclusion')
    add_body(
        doc,
        f'SmartCare AI provides a unified view of measurement, personal status, coverage heatmaps, internal '
        f'radar alerts and twin simulation. During cooperative training at {EMPLOYER}, {STUDENT} ({SID}) '
        'documented and verified the web structure, pages and APIs that connect citizen measurements to '
        'privacy-aware maps and admin operational views.',
    )
    add_h2(doc, '4.2 Problems and Difficulties')
    add_body(
        doc,
        'Balancing measurement usefulness with privacy, keeping bilingual UI consistent, distinguishing loopback '
        'demos from WAN results, and coordinating meeting attendance with development milestones were the main '
        'difficulties.',
    )
    add_h2(doc, '4.3 Recommendations and Future Work')
    add_bullets(doc, [
        'Deploy behind HTTPS with speed enabled; validate against a reference speed tool.',
        'Strengthen anti-Sybil identity controls before wide public collection.',
        'Expand automated tests and security review (CSRF where needed, distributed rate limits).',
        'Conduct field trials across Hail neighborhoods with Android/iOS clients.',
        'Keep AI/radar outputs clearly labeled as assistive analytics, not certified KPIs.',
    ])

    add_h1(doc, 'References')
    add_bullets(doc, [
        'SmartCare project README — local run, protocol limits and privacy rules.',
        'Flask documentation — routing and templating.',
        'OWASP Password Storage Cheat Sheet — PBKDF2 guidance.',
        'Leaflet / OpenStreetMap tile usage policies.',
        'stc cooperative training workplace sessions (Hail) — photographic evidence.',
    ])
    page_break(doc)

    # Appendices
    add_appendix_h(doc, 'Appendix A Source Evidence Register')
    add_table(
        doc, 6, 'Evidence register',
        ['ID', 'Evidence', 'Location / note'],
        [
            ['E01', 'stc Hail building photo', 'Figure 1'],
            ['E02', 'Meeting room / certificate steps', 'Figure 2'],
            ['E03', 'Share & Save meeting photo', 'Workplace appendix'],
            ['E04', 'Architecture / UML figures', 'Figures 3–8, 17'],
            ['E05', 'UI page screenshots', 'Figures 9–16'],
            ['E06', 'Source modules', 'flask_app.py, core.py, templates/, static/'],
            ['E07', 'Code appendix figures', 'Figures 20–23 (Appendix D)'],
            ['E08', 'stc cover logo', 'Cover page training logo'],
            ['E09', 'Monthly reports MR1–MR4', 'MR*_SmartCare_filled.docx'],
            ['E10', 'Presentation', 'SmartCare_Presentation_Najd.pptx'],
        ],
    )
    add_figure(doc, 'fig_meeting_share_save.jpg', 18, 'Collaborative meeting evidence — stc Share & Save', width=5.6)
    add_figure(doc, 'fig_meeting_boardroom.jpg', 19, 'Additional workplace evidence — boardroom session', width=5.6)

    add_appendix_h(doc, 'Appendix B Quality Classification Example')
    add_body(
        doc,
        'Example: a measurement with download=64.1 Mbps, upload=15.8 Mbps, ping=71 ms is classified Good for '
        'download (≥50), Good for upload (≥10), and Moderate for latency (50–100 ms). Map color follows the '
        'metric selected by the user/admin filter. This rule-based interpretation is transparent and does not '
        'claim statistical confidence intervals.',
    )

    add_appendix_h(doc, 'Appendix C Editable PlantUML Sources')
    add_body(
        doc,
        'The accompanying PlantUML folder (report_assets/plantuml) contains six English source files and '
        'PNG previews. The diagrams cover architecture, use cases, the database, speed-test sequence, '
        'heatmap privacy activity and navigation. A PlantUML installation can regenerate the images from '
        'the .puml files after changes to the system. Figures 3–8 in this report were rendered with '
        'PlantUML 1.2024.8. Interface figures 10–17 were captured from the running local server. Training '
        'photos were taken at the stc Hail site for academic documentation.',
    )
    add_bullets(doc, [
        '01_architecture.puml  System Architecture',
        '02_usecases.puml  Use Case Diagram',
        '03_erd.puml  Database Entity Relationship Diagram',
        '04_sequence.puml  Speed Test and Save Measurement Sequence',
        '05_activity.puml  Heatmap Aggregation and Privacy Workflow',
        '06_navigation.puml  Navigation Map',
    ])
    add_body(doc, 'Regeneration command example:')
    try:
        p = doc.add_paragraph(style='Report Code')
    except KeyError:
        p = doc.add_paragraph(style='Normal')
    run = p.add_run(
        'java -jar report_assets/plantuml.jar -tpng '
        'report_assets/plantuml/*.puml'
    )
    set_run_times(run, size=9)
    run.font.name = 'Consolas'

    add_appendix_h(doc, 'Appendix D Selected Implementation Code')
    add_body(
        doc,
        'This appendix presents selected implementation evidence as code figures captured from the '
        'SmartCare source modules. Each figure shows a focused excerpt used in authentication, '
        'privacy cell indexing, database schema and the speed-test API.',
    )

    add_h2(doc, 'D.1 Login and Home Routes')
    add_figure(
        doc, 'code_fig_login_routes.png', 20,
        'Login authentication and home routes implementation (flask_app.py)',
        width=6.1,
    )

    add_h2(doc, 'D.2 Cell Indexing and Quality Classification')
    add_figure(
        doc, 'code_fig_core_cells.png', 21,
        'Cell indexing and quality classification helpers (core.py)',
        width=6.1,
    )

    add_h2(doc, 'D.3 Application and Database Configuration')
    add_figure(
        doc, 'code_fig_schema.png', 22,
        'Application database schema for users and measurements (core.py)',
        width=6.1,
    )

    add_h2(doc, 'D.4 Speed Session API Helpers')
    add_figure(
        doc, 'code_fig_speed_api.png', 23,
        'Speed session and download API helpers (flask_app.py)',
        width=6.1,
    )

    # Force Normal style defaults closer to template
    try:
        normal = doc.styles['Normal']
        normal.font.name = 'Times New Roman'
        normal.font.size = Pt(12)
        normal.paragraph_format.line_spacing = 1.5
        normal.paragraph_format.space_after = Pt(4)
        rPr = normal.element.get_or_add_rPr()
        rFonts = rPr.get_or_add_rFonts()
        rFonts.set(qn('w:ascii'), 'Times New Roman')
        rFonts.set(qn('w:hAnsi'), 'Times New Roman')
        rFonts.set(qn('w:eastAsia'), 'Times New Roman')
        rFonts.set(qn('w:cs'), 'Times New Roman')
    except Exception:
        pass

    doc.save(str(OUT))
    print('Saved draft', OUT)
    return OUT


def update_with_word(path: Path) -> Path:
    import win32com.client

    word = win32com.client.DispatchEx('Word.Application')
    word.Visible = False
    word.DisplayAlerts = 0
    abs_path = str(path.resolve())
    final_path = str(OUT_FINAL.resolve())
    try:
        wdoc = word.Documents.Open(abs_path)
        # Update all fields including TOC / PAGE
        try:
            wdoc.Fields.Update()
        except Exception as e:
            print('Fields.Update warning:', e)
        try:
            for toc in wdoc.TablesOfContents:
                toc.Update()
        except Exception as e:
            print('TOC update warning:', e)
        try:
            for tof in wdoc.TablesOfFigures:
                tof.Update()
        except Exception as e:
            print('TOF update warning:', e)

        # Repaginate
        try:
            word.ActiveDocument.Repaginate()
        except Exception:
            pass

        # Second pass update for page numbers in TOC
        try:
            wdoc.Fields.Update()
            for toc in wdoc.TablesOfContents:
                toc.Update()
        except Exception:
            pass

        wdoc.SaveAs(final_path)
        wdoc.Save()
        wdoc.Close(False)
        print('Word finalized', final_path)
    finally:
        word.Quit()
    # Also overwrite main OUT with finalized version
    shutil.copy2(final_path, path)
    print('Copied final over', path)
    return Path(final_path)


if __name__ == '__main__':
    out = build_document()
    time.sleep(0.5)
    update_with_word(out)
    print('DONE')
