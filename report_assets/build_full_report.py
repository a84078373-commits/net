# -*- coding: utf-8 -*-
"""Build full ALjowhara-style SmartCare project report for Najd Salem ALshammari."""
from pathlib import Path
from docx import Document
from docx.shared import Inches, Pt, Cm, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml.ns import qn
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

ROOT = Path(r'C:\Users\Administrator\Desktop\backend')
FIG = ROOT / 'report_assets' / 'figures'
OUT_DOC = ROOT / 'SmartCare_Project_Report_Najd.docx'
OUT_PPT = ROOT / 'SmartCare_Presentation_Najd.pptx'

STUDENT = 'Najd Salem ALshammari'
SID = '202310875'
EMPLOYER = 'stc'
ADVISOR = 'Sabiha Begum'
PROJECT = 'SmartCare AI — Internet Quality Measurement Platform'
PROJECT_AR = 'منصة SmartCare AI لقياس جودة الإنترنت وخرائط التغطية'


def set_run_font(run, size=11, bold=False, color=None):
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = 'Calibri'
    r = run._element
    rPr = r.get_or_add_rPr()
    rFonts = rPr.get_or_add_rFonts()
    rFonts.set(qn('w:ascii'), 'Calibri')
    rFonts.set(qn('w:hAnsi'), 'Calibri')
    if color:
        run.font.color.rgb = RGBColor(*color)


def P(doc, text='', bold=False, size=11, center=False, space_after=8, color=None):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    set_run_font(run, size=size, bold=bold, color=color)
    p.paragraph_format.space_after = Pt(space_after)
    p.paragraph_format.space_before = Pt(0)
    return p


def bullets(doc, items, size=11):
    for it in items:
        p = doc.add_paragraph(it, style='List Bullet')
        for r in p.runs:
            set_run_font(r, size=size)


def table(doc, headers, rows, col_widths=None):
    t = doc.add_table(rows=1 + len(rows), cols=len(headers))
    t.style = 'Table Grid'
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = t.rows[0].cells[i]
        cell.text = ''
        p = cell.paragraphs[0]
        run = p.add_run(h)
        set_run_font(run, size=10, bold=True)
        # light purple header shading
        sh = cell._tePr if False else None
        try:
            from docx.oxml import OxmlElement
            tc = cell._tc
            tcPr = tc.get_or_add_tcPr()
            shd = OxmlElement('w:shd')
            shd.set(qn('w:fill'), 'EDE9FE')
            shd.set(qn('w:val'), 'clear')
            tcPr.append(shd)
        except Exception:
            pass
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = t.rows[ri + 1].cells[ci]
            cell.text = ''
            p = cell.paragraphs[0]
            run = p.add_run(str(val))
            set_run_font(run, size=9)
    if col_widths:
        for row in t.rows:
            for i, w in enumerate(col_widths):
                row.cells[i].width = Cm(w)
    doc.add_paragraph()
    return t


def fig(doc, filename, caption, width=5.9):
    path = FIG / filename
    if not path.exists():
        P(doc, f'[Missing figure: {filename}]', bold=True, color=(180, 0, 0))
        return
    doc.add_picture(str(path), width=Inches(width))
    doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
    P(doc, caption, bold=True, size=10, center=True, space_after=12)


def code_block(doc, title, code):
    P(doc, title, bold=True, size=11)
    p = doc.add_paragraph()
    run = p.add_run(code)
    set_run_font(run, size=8)
    run.font.name = 'Consolas'
    p.paragraph_format.space_after = Pt(10)


def build_report():
    doc = Document()
    for s in doc.sections:
        s.top_margin = Cm(1.8)
        s.bottom_margin = Cm(1.8)
        s.left_margin = Cm(2.0)
        s.right_margin = Cm(2.0)

    # ===== COVER =====
    for line in [
        'Kingdom of Saudi Arabia',
        'Ministry of Higher Education',
        'University of Hail',
        'College of Computer Science and Engineering',
        'Department of Computer Science',
        'Cooperative Training Program',
    ]:
        P(doc, line, bold=True, size=13, center=True, space_after=2)
    doc.add_paragraph()
    P(doc, 'Project Title:', bold=True, size=12, center=True)
    P(doc, PROJECT, bold=True, size=16, center=True, color=(79, 0, 140))
    P(doc, PROJECT_AR, size=13, center=True)
    doc.add_paragraph()
    P(doc, f'Training Organization: {EMPLOYER} (Hail / حائل)', bold=True, size=12, center=True)
    P(doc, f'Under Supervision of Academic Advisor: {ADVISOR}', size=12, center=True)
    doc.add_paragraph()
    P(doc, 'Submitted by:', bold=True, size=12, center=True)
    P(doc, STUDENT, bold=True, size=14, center=True)
    P(doc, f'Student ID: {SID}', size=12, center=True)
    P(doc, 'Academic Year: 2025 / 2026', size=11, center=True)
    doc.add_page_break()

    # ===== TOC =====
    doc.add_heading('Table of Contents', level=1)
    bullets(doc, [
        'List of Figures',
        'List of Tables',
        'List of Appendices',
        'Abstract',
        'CHAPTER 1  INTRODUCTION AND PROJECT CONTEXT',
        '   1.0 Introduction',
        '   1.1 Training Organization — stc',
        '   1.2 Project Vision and Mission',
        '   1.3 Main Objectives',
        '   1.4 Review Method and Evidence Boundaries',
        'CHAPTER 2  TASKS, RESPONSIBILITIES AND CHALLENGES',
        '   2.1 Analysis and Documentation Tasks',
        '   2.2 System Responsibilities',
        '   2.3 Challenges and Observed Limitations',
        '   2.4 Technical Skills Demonstrated by the Project',
        'CHAPTER 3  APPLICATION OVERVIEW',
        '   3.1 Problem Statement and Motivation',
        '   3.2 Project Overview',
        '   3.3 Scope and Project Objectives',
        '   3.4 Project Phases and Solution Methodology',
        '   3.5 Development Environment and Modules',
        '   3.6 Phase 1 Analysis',
        '   3.7 Phase 2 Design',
        '   3.8 Phase 3 Implementation and Testing',
        'CHAPTER 4  CONCLUSIONS',
        'References',
        'Appendix A  Source Evidence Register',
        'Appendix B  Quality Classification Example',
        'Appendix C  Diagram Source Notes',
        'Appendix D  Selected Implementation Code',
    ])
    doc.add_page_break()

    doc.add_heading('List of Figures', level=1)
    bullets(doc, [
        'Figure 1: stc training site — Hail building exterior',
        'Figure 2: stc meeting room (Hail) — certificate steps session',
        'Figure 3: System Architecture',
        'Figure 4: Use Case Diagram',
        'Figure 5: Database Entity Relationship Diagram',
        'Figure 6: Speed Test and Save Measurement Sequence',
        'Figure 7: Heatmap Aggregation and Privacy Workflow',
        'Figure 8: Navigation Map',
        'Figure 9: Home / Dashboard Page',
        'Figure 10: Authentication Page',
        'Figure 11: My Network Status Page',
        'Figure 12: Network Analysis / Heatmap Page',
        'Figure 13: Help Page',
        'Figure 14: Outage Radar (Admin)',
        'Figure 15: Digital Twin (Admin)',
        'Figure 16: Admin Settings Panel',
        'Figure 17: Quality Classes Chart (Download)',
        'Figure 18: Collaborative meeting evidence — stc Share & Save',
        'Figure 19: Selected login route implementation (flask_app.py)',
        'Figure 20: Database schema helpers (core.py)',
    ])

    doc.add_heading('List of Tables', level=1)
    bullets(doc, [
        'Table 1: Implementation environment and modules',
        'Table 2: Functional requirements derived from implemented behavior',
        'Table 3: Database entities and important constraints',
        'Table 4: Quality thresholds and interpretation',
        'Table 5: Verification coverage and acceptance criteria',
        'Table 6: Evidence register',
    ])

    doc.add_heading('List of Appendices', level=1)
    bullets(doc, [
        'Appendix A: Source Evidence Register',
        'Appendix B: Quality Classification Example',
        'Appendix C: Diagram Source Notes',
        'Appendix D: Selected Implementation Code',
    ])
    doc.add_page_break()

    # ===== ABSTRACT =====
    doc.add_heading('Abstract', level=1)
    P(doc,
      'SmartCare AI is a bilingual web application for measuring real network speed, mapping coverage '
      'quality across geographic cells in Hail, and supporting operator views such as predictive outage '
      'radar and digital-twin simulation. The implementation uses Python (Flask), SQLite, HTML, CSS, '
      'JavaScript and Leaflet maps. Users register or sign in, run an explicit speed test against the '
      'server, save privacy-preserving measurements, and inspect personal status and public heatmaps. '
      'Admin roles unlock radar, digital twin and configuration panels. Quality classes are derived from '
      'configurable thresholds in quality.json rather than a black-box machine-learning model.')
    P(doc,
      'This report documents the supplied source code, database relationships, navigation, measurement '
      f'protocol and observed interfaces. Training evidence from {EMPLOYER} in Hail is included. The '
      'review identifies useful measures (PBKDF2 passwords, hashed sessions, cell rounding, retention) '
      'and remaining gates before operational deployment (public HTTPS WAN validation, stronger anti-abuse, '
      'security review). No certified telecom KPI compliance or nationwide launch is claimed.')
    doc.add_page_break()

    # ===== CHAPTER 1 =====
    doc.add_heading('CHAPTER 1  INTRODUCTION AND PROJECT CONTEXT', level=1)
    doc.add_heading('1.0 Introduction', level=2)
    P(doc,
      'Internet quality varies by location, time and load. Citizens need a transparent way to measure '
      'download, upload and HTTP latency; operators need aggregated views without exposing exact home '
      'coordinates. SmartCare AI addresses this learning and demonstration problem through a centralized '
      'web interface that connects measurement, storage, heatmap aggregation and admin operational tools. '
      'Its output supports awareness and planning discussions; it does not replace official regulatory '
      'measurement campaigns.')

    doc.add_heading('1.1 Training Organization — stc', level=2)
    P(doc,
      'The cooperative training organization is stc (Saudi Telecom Company). The Hail site provided a '
      'professional environment with modern meeting rooms, collaborative sessions and brand-aligned '
      'facilities. During training, the intern attended team meetings and digital-product briefings '
      '(including sessions such as stc Share & Save and certificate workflow presentations). SmartCare AI '
      'uses stc visual identity in the web interface as a training prototype for network-quality awareness. '
      'The report documents the prototype rather than claiming an official production deployment.')
    fig(doc, 'fig01_stc_building.jpg', 'Figure 1: stc training site — Hail building exterior')
    fig(doc, 'fig02_stc_meeting_room.jpg', 'Figure 2: stc meeting room (Hail) — certificate steps session')
    fig(doc, 'fig_meeting_share_save.jpg', 'Figure 18 (preview): Collaborative meeting — stc Share & Save')

    doc.add_heading('1.2 Project Vision and Mission', level=2)
    P(doc,
      'Vision: clearer local visibility of network quality for Hail through citizen measurements and '
      'aggregated maps. Mission in this version: connect demonstration and real local measurements with '
      'an explainable classification engine and a usable bilingual interface. A future operational version '
      'would require validated WAN deployment, controlled workflows and independent evaluation.')

    doc.add_heading('1.3 Main Objectives', level=2)
    bullets(doc, [
        'Provide a consolidated bilingual web view of network status and coverage quality.',
        'Link authenticated measurements to privacy-preserving geographic cells.',
        'Rank/classify quality using explicit thresholds (download, upload, latency).',
        'Generate operator-oriented radar and digital-twin views for admins.',
        'Summarize KPIs, trends and heatmap layers for planning discussions.',
        'Document architecture, pages, APIs and training evidence for coop evaluation.',
    ])

    doc.add_heading('1.4 Review Method and Evidence Boundaries', level=2)
    P(doc,
      'The analysis covers application source areas: flask_app.py routes, core helpers, templates, static '
      'assets, i18n, WhatsApp/Green API helpers, twin helpers, quality.json and README. Static code review '
      'establishes implemented behavior. Local browser captures establish that documented pages open in the '
      'reviewed environment. The review does not establish production security certification, predictive '
      'validity of outage scores, or high-load performance.')
    doc.add_page_break()

    # ===== CHAPTER 2 =====
    doc.add_heading('CHAPTER 2  TASKS, RESPONSIBILITIES AND CHALLENGES', level=1)
    doc.add_heading('2.1 Analysis and Documentation Tasks', level=2)
    bullets(doc, [
        'Examined project structure and traced data from SQLite to interfaces.',
        'Modeled architecture, use cases, ER relationships, sequences and navigation.',
        'Captured Arabic/English interface figures from the running web application.',
        'Collected workplace evidence photos from stc Hail meetings and building exterior.',
        'Prepared monthly coop reports (MR1–MR4) and this final report/presentation.',
    ])

    doc.add_heading('2.2 System Responsibilities', level=2)
    P(doc,
      'SmartCare is responsible for account lifecycle, measurement sessions, heatmap aggregation, '
      'language switching, and role-gated admin pages. The speed subsystem validates session tokens, '
      'transfer sizes and timing consistency before accepting a published measurement. Aggregation never '
      'returns raw individual GPS points publicly; only cell indices and statistics are exposed.')

    doc.add_heading('2.3 Challenges and Observed Limitations', level=2)
    bullets(doc, [
        'Localhost speed tests measure the path to the development machine, not public internet capacity.',
        'True WAN measurement requires a public HTTPS origin with SMARTCARE_SPEED_ENABLED=1.',
        'Client timing can be manipulated; server checks are consistency checks, not hardware attestation.',
        'Jitter and packet loss fields exist but are not actively measured in the current protocol.',
        'AI analysis is assistive and depends on configured Gemini availability.',
    ])

    doc.add_heading('2.4 Technical Skills Demonstrated by the Project', level=2)
    bullets(doc, [
        'Python Flask routing, Jinja templates, REST JSON APIs and SQLite persistence.',
        'Authentication (PBKDF2), hashed sessions, admin authorization gates.',
        'Front-end: responsive CSS, JavaScript fetch clients, Chart.js and Leaflet maps.',
        'Geospatial cell aggregation, privacy thresholds and retention cleanup.',
        'Bilingual i18n (Arabic RTL / English LTR) and WhatsApp OTP integration hooks.',
        'Technical documentation, UML-style diagrams and evidence-based reporting.',
    ])
    doc.add_page_break()

    # ===== CHAPTER 3 =====
    doc.add_heading('CHAPTER 3  APPLICATION OVERVIEW', level=1)
    doc.add_heading('3.1 Problem Statement and Motivation', level=2)
    P(doc,
      'Isolated speed-test numbers do not explain neighborhood coverage. The main challenges are combining '
      'measurement evidence with location privacy, comparing quality across cells, identifying weak areas, '
      'supporting operator awareness (radar/twin), and presenting results in one clear bilingual interface.')

    doc.add_heading('3.2 Project Overview', level=2)
    P(doc,
      'SmartCare AI is a Flask server-rendered application with JSON APIs for web and mobile clients. It '
      'includes a dashboard home, login, network status with speed test, heatmap analysis, help, and '
      'admin-only radar/twin/settings. Shared modules provide database access, quality classification, '
      'translations and optional WhatsApp/AI integrations.')

    doc.add_heading('3.3 Scope and Project Objectives', level=2)
    P(doc,
      'Implemented scope supports authentication, on-demand measurement, personal history, public heatmap '
      'after privacy gates, complaints/alerts data model, and admin operational views. Out of scope for this '
      'training version: certified regulatory reporting, automatic background testing, and multi-worker '
      'distributed rate limiting without an external store such as Redis.')

    doc.add_heading('3.4 Project Phases and Solution Methodology', level=2)
    P(doc,
      'Documentation work is organized into analysis, design, implementation review and verification. '
      'Analysis maps features to source evidence. Design translates structure into diagrams. Implementation '
      'review explains pages and queries. Verification combines local page captures with code-based checks '
      'and an acceptance matrix. This is a documentation sequence aligned with delivered code.')

    doc.add_heading('3.5 Development Environment and Modules', level=2)
    P(doc, 'Table 1: Implementation environment and modules', bold=True, size=10)
    table(doc, ['Component', 'Responsibility'], [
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
    ])

    # Phase 1
    doc.add_heading('3.6 Phase 1 Analysis', level=2)
    doc.add_heading('3.6.1 Stakeholders and Roles', level=3)
    P(doc,
      'Intended user groups are citizens (measure and view maps), admins/operators (radar, twin, settings), '
      'and the coop intern/faculty for documentation. The code stores is_admin and gates admin routes. '
      'Citizen pages remain available after login; public heatmap statistics are available according to privacy rules.')

    doc.add_heading('3.6.2 Functional Requirements', level=3)
    P(doc, 'Table 2: Functional requirements derived from implemented behavior', bold=True, size=10)
    table(doc, ['ID', 'Requirement', 'Evidence'], [
        ['FR01', 'Sign in / register / logout', '/login, /logout, /api/auth/*'],
        ['FR02', 'WhatsApp verification flow', '/api/auth/whatsapp/*'],
        ['FR03', 'Language switch AR/EN', '/lang/<code>, cookie lang'],
        ['FR04', 'Dashboard KPIs and trends', '/ , /api/dashboard/summary'],
        ['FR05', 'Speed test session', '/status, /api/speed/*'],
        ['FR06', 'Save & list measurements', 'POST /api/network-tests, /mine'],
        ['FR07', 'Public heatmap & stats', '/map, /api/network-heatmap'],
        ['FR08', 'Outage radar (admin)', '/radar, /api/outage-radar'],
        ['FR09', 'Digital twin (admin)', '/twin, /api/digital-twin*'],
        ['FR10', 'Admin panel', '/admin, /api/admin/*'],
        ['FR11', 'Help / guidance', '/help'],
        ['FR12', 'Complaints / alert subscriptions', '/api/complaints, /api/alert-subscriptions'],
    ])

    doc.add_heading('3.6.3 Quality Requirements and Scope', level=3)
    bullets(doc, [
        'Privacy: round location to 0.01° cells; suppress sparse public cells.',
        'Security: PBKDF2-HMAC-SHA256 passwords; store session token hashes only.',
        'Usability: Arabic RTL default with English LTR switch.',
        'Integrity: validate speed-session sizes/timings before accepting measurements.',
        'Retention: cleanup of old measurements/complaints while server runs (~90 days guidance).',
    ])

    # Phase 2 Design
    doc.add_heading('3.7 Phase 2 Design', level=2)
    doc.add_heading('3.7.1 System Architecture', level=3)
    P(doc,
      'Browser clients call Flask pages and APIs. Authenticated requests carry session cookies or bearer '
      'tokens. Speed tests allocate a short-lived test session; the client performs ping/download/upload; '
      'the server validates totals before accepting a measurement. Heatmap queries aggregate cells '
      'server-side. Admin pages are gated by is_admin checks.')
    fig(doc, 'fig03_architecture.png', 'Figure 3: System Architecture')

    doc.add_heading('3.7.2 Use Case Diagram', level=3)
    P(doc,
      'Citizen actors register/login, run tests, view status/maps and switch language. Admin actors access '
      'radar, twin and settings. The system actor enforces aggregation and privacy gates.')
    fig(doc, 'fig04_usecase.png', 'Figure 4: Use Case Diagram')

    doc.add_heading('3.7.3 Database Entity Relationship Diagram', level=3)
    P(doc,
      'Core entities are users, auth_sessions, network_measurements, service_complaints, '
      'alert_subscriptions, app_settings and whatsapp_otps. Measurements reference users and store cell indices.')
    fig(doc, 'fig05_er.png', 'Figure 5: Database Entity Relationship Diagram')

    doc.add_heading('3.7.4 Speed Test Sequence', level=3)
    P(doc,
      'The measurement rebuild/save sequence starts on /status, creates a speed session, transfers data, '
      'then posts a validated network-test record.')
    fig(doc, 'fig06_speed_sequence.png', 'Figure 6: Speed Test and Save Measurement Sequence')

    doc.add_heading('3.7.5 Heatmap / Privacy Workflow', level=3)
    P(doc,
      'Raw measurements are rounded into cells, aggregated, filtered by privacy thresholds, then published '
      'as colored polygons or suppressed/greyed when insufficient.')
    fig(doc, 'fig07_heatmap_workflow.png', 'Figure 7: Heatmap Aggregation and Privacy Workflow')

    doc.add_heading('3.7.6 Navigation Map', level=3)
    fig(doc, 'fig08_navigation.png', 'Figure 8: Navigation Map')

    doc.add_heading('3.7.7 Data Dictionary and Integrity Rules', level=3)
    P(doc, 'Table 3: Database entities and important constraints', bold=True, size=10)
    table(doc, ['Entity', 'Key fields', 'Integrity notes'], [
        ['users', 'id, phone, salt, password_hash, is_admin', 'phone UNIQUE; PBKDF2 iterations stored'],
        ['auth_sessions', 'token_hash, user_id, expires', 'token hash only; cascade on user delete'],
        ['network_measurements', 'download/upload/ping, cell_y/x, session_id', 'UNIQUE(user,cell,hour_bucket); session_id UNIQUE'],
        ['service_complaints', 'user_id, cell, category, severity', 'indexed by geo/time'],
        ['alert_subscriptions', 'user_id, cell, channel, active', 'UNIQUE(user,cell,channel)'],
        ['whatsapp_otps', 'phone, code_hash, expires_at', 'hashed codes; attempt limits'],
        ['app_settings', 'key, value', 'runtime admin configuration'],
    ])

    doc.add_heading('3.7.8 Quality Calculation and Interpretation', level=3)
    P(doc,
      'Classification uses explicit thresholds from quality.json. Download/upload use ascending bands; '
      'HTTP latency uses descending bands. The dashboard donut and map colors reflect the selected metric.')
    P(doc, 'Table 4: Quality thresholds and interpretation', bold=True, size=10)
    table(doc, ['Metric', 'Very poor', 'Poor', 'Moderate', 'Good'], [
        ['Download Mbps', '< 5', '5 to < 15', '15 to < 50', '≥ 50'],
        ['Upload Mbps', '< 1', '1 to < 3', '3 to < 10', '≥ 10'],
        ['HTTP latency ms', '> 200', '100–200', '50–100', '≤ 50'],
    ])
    fig(doc, 'fig_quality_classes.png', 'Figure 17: Quality Classes Chart (Download)')

    # Phase 3 Implementation
    doc.add_heading('3.8 Phase 3 Implementation and Testing', level=2)
    doc.add_heading('3.8.1 Authentication and Language Handling', level=3)
    P(doc,
      'Login and register forms post to /login. Passwords are hashed with PBKDF2-HMAC-SHA256. Sessions are '
      'long-lived until logout in the web UI. Language is selected via /lang/en or /lang/ar and stored in a '
      'cookie; templates render RTL or LTR accordingly through i18n helpers.')

    doc.add_heading('3.8.2 Interface Implementation', level=3)
    P(doc, 'Home and Dashboard Page', bold=True)
    P(doc,
      'The home dashboard shows KPI cards (total measurements, estimated quality, good/weak site shares), '
      'a live heatmap preview for Hail, download-quality distribution, performance indicators and trend charts.')
    fig(doc, 'fig09_home.png', 'Figure 9: Home / Dashboard Page')

    P(doc, 'Authentication Page', bold=True)
    P(doc,
      'The login page uses stc branding and supports phone + password authentication, country code selection, '
      'and registration / reset modes.')
    fig(doc, 'fig10_login.png', 'Figure 10: Authentication Page')

    P(doc, 'My Network Status', bold=True)
    P(doc,
      'The status page hosts personal network summary, speed-test controls and AI-assist sections for '
      'logged-in users.')
    fig(doc, 'fig11_status.png', 'Figure 11: My Network Status Page')

    P(doc, 'Network Analysis / Heatmap', bold=True)
    P(doc,
      'The map page renders Leaflet cell polygons colored by metric class, with filters for time window and thresholds.')
    fig(doc, 'fig12_map.png', 'Figure 12: Network Analysis / Heatmap Page')

    P(doc, 'Help Page', bold=True)
    fig(doc, 'fig13_help.png', 'Figure 13: Help Page')

    P(doc, 'Outage Radar (Admin)', bold=True)
    P(doc,
      'Admin radar presents cell risk markers, operations-room alerts and a 24-hour risk/response chart.')
    fig(doc, 'fig14_radar.png', 'Figure 14: Outage Radar (Admin)')

    P(doc, 'Digital Twin (Admin)', bold=True)
    P(doc,
      'The twin page supports what-if simulation views for planning demos, separate from live citizen measurements.')
    fig(doc, 'fig15_twin.png', 'Figure 15: Digital Twin (Admin)')

    P(doc, 'Admin Settings Panel', bold=True)
    fig(doc, 'fig16_admin.png', 'Figure 16: Admin Settings Panel')

    doc.add_heading('3.8.3 Testing Methodology', level=3)
    P(doc, 'Table 5: Verification coverage and acceptance criteria', bold=True, size=10)
    table(doc, ['Area', 'Method', 'Acceptance'], [
        ['Page open', 'Local browser capture of each route', 'Page renders without server error'],
        ['Auth', 'Login with demo/admin accounts', 'Session established; logout clears access'],
        ['Admin gate', 'Non-admin vs admin on /radar,/twin,/admin', '403 denied vs full UI'],
        ['i18n', 'Switch /lang/en and /lang/ar', 'Labels and direction change'],
        ['Speed API', 'Create session when enabled', 'Session token returned; disabled mode rejected'],
        ['Heatmap', 'Open /map with seeded measurements', 'Polygons/KPIs visible when data exists'],
        ['Privacy', 'Code review of aggregation thresholds', 'Sparse cells suppressed per rules'],
        ['WAN launch', 'Not completed in training lab', 'Remaining gate: public HTTPS validation'],
    ])

    doc.add_heading('3.8.4 Observed Results and Limitations', level=3)
    P(doc,
      'In the reviewed local environment the dashboard displayed seeded measurements (thousands of rows), '
      'heatmap layers, and admin radar/twin screens after admin login. Limitations remain: localhost results '
      'are not public-internet capacity proofs; outage scores are heuristic; AI text is assistive; field trials '
      'on real devices over WAN HTTPS are still required before any operational claim.')
    doc.add_page_break()

    # ===== CHAPTER 4 =====
    doc.add_heading('CHAPTER 4  CONCLUSIONS', level=1)
    doc.add_heading('4.1 Conclusion', level=2)
    P(doc,
      f'SmartCare AI provides a unified view of measurement, personal status, coverage heatmaps, internal '
      f'radar alerts and twin simulation. During cooperative training at {EMPLOYER}, {STUDENT} ({SID}) '
      'documented and verified the web structure, pages and APIs that connect citizen measurements to '
      'privacy-aware maps and admin operational views.')

    doc.add_heading('4.2 Problems and Difficulties', level=2)
    P(doc,
      'Balancing measurement usefulness with privacy, keeping bilingual UI consistent, distinguishing loopback '
      'demos from WAN results, and coordinating meeting attendance with development milestones were the main '
      'difficulties.')

    doc.add_heading('4.3 Recommendations and Future Work', level=2)
    bullets(doc, [
        'Deploy behind HTTPS with speed enabled; validate against a reference speed tool.',
        'Strengthen anti-Sybil identity controls before wide public collection.',
        'Expand automated tests and security review (CSRF where needed, distributed rate limits).',
        'Conduct field trials across Hail neighborhoods with Android/iOS clients.',
        'Keep AI/radar outputs clearly labeled as assistive analytics, not certified KPIs.',
    ])

    doc.add_heading('References', level=1)
    bullets(doc, [
        'SmartCare project README — local run, protocol limits and privacy rules.',
        'Flask documentation — routing and templating.',
        'OWASP Password Storage Cheat Sheet — PBKDF2 guidance.',
        'Leaflet / OpenStreetMap tile usage policies.',
        'stc cooperative training workplace sessions (Hail) — photographic evidence.',
    ])
    doc.add_page_break()

    # ===== APPENDICES =====
    doc.add_heading('Appendix A  Source Evidence Register', level=1)
    P(doc, 'Table 6: Evidence register', bold=True, size=10)
    table(doc, ['ID', 'Evidence', 'Location / note'], [
        ['E01', 'stc Hail building photo', 'Figure 1'],
        ['E02', 'Meeting room / certificate steps', 'Figure 2'],
        ['E03', 'Share & Save meeting photo', 'Figure 18 / appendix'],
        ['E04', 'Architecture / UML figures', 'Figures 3–8, 17'],
        ['E05', 'UI page screenshots', 'Figures 9–16'],
        ['E06', 'Source modules', 'flask_app.py, core.py, templates/, static/'],
        ['E07', 'Monthly reports MR1–MR4', 'MR*_SmartCare_filled.docx'],
        ['E08', 'Presentation', 'SmartCare_Presentation_Najd.pptx'],
    ])
    fig(doc, 'fig_meeting_share_save.jpg', 'Figure 18: Collaborative meeting evidence — stc Share & Save')
    fig(doc, 'fig_meeting_boardroom.jpg', 'Additional workplace evidence — boardroom session')
    fig(doc, 'fig_meeting_challenge.png', 'Additional workplace evidence — challenge/acceleration session')

    doc.add_heading('Appendix B  Quality Classification Example', level=1)
    P(doc,
      'Example: a measurement with download=64.1 Mbps, upload=15.8 Mbps, ping=71 ms is classified Good for '
      'download (≥50), Good for upload (≥10), and Moderate for latency (50–100 ms). Map color follows the '
      'metric selected by the user/admin filter. This rule-based interpretation is transparent and does not '
      'claim statistical confidence intervals.')

    doc.add_heading('Appendix C  Diagram Source Notes', level=1)
    P(doc,
      'Figures 3–8 and 17 were generated from the implemented module boundaries and database schema using '
      'Python/Matplotlib diagram scripts stored under report_assets/. Interface figures 9–16 were captured '
      'from the running local server (http://localhost:8765) with Playwright. Training photos were taken at '
      'the stc Hail site and included with consent for academic documentation.')

    doc.add_heading('Appendix D  Selected Implementation Code', level=1)
    code_block(doc, 'Figure 19: Home route and language cookie switch (flask_app.py excerpt)',
               """@app.get('/lang/<code>')
def set_lang(code):
    response = redirect(safe_next(request.args.get('next'), url_for('home')))
    set_lang_cookie(response, normalize_lang(code) or DEFAULT_LANG)
    return response

@app.get('/')
def home():
    return render_template('home.html')""")

    code_block(doc, 'Figure 20: Core schema creation (core.py excerpt)',
               """CREATE TABLE IF NOT EXISTS users(
  id TEXT PRIMARY KEY, phone TEXT UNIQUE NOT NULL, name TEXT NOT NULL,
  salt TEXT NOT NULL, password_hash TEXT NOT NULL,
  hash_iterations INTEGER NOT NULL DEFAULT 600000,
  is_admin INTEGER NOT NULL DEFAULT 0, created_at REAL NOT NULL DEFAULT 0);

CREATE TABLE IF NOT EXISTS network_measurements(
  id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  download_mbps REAL NOT NULL, upload_mbps REAL NOT NULL, ping_ms REAL NOT NULL,
  cell_y INTEGER, cell_x INTEGER, measurement_time REAL NOT NULL,
  session_id TEXT UNIQUE NOT NULL, hour_bucket INTEGER NOT NULL,
  UNIQUE(user_id, cell_y, cell_x, hour_bucket));""")

    P(doc, '— End of Report —', bold=True, size=12, center=True)
    doc.save(OUT_DOC)
    print('Wrote', OUT_DOC)
    return OUT_DOC


def build_pptx():
    prs = Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)
    PURPLE = PRGB(0x4F, 0x00, 0x8C)
    WHITE = PRGB(0xFF, 0xFF, 0xFF)
    DARK = PRGB(0x1A, 0x1A, 0x2E)

    def bg(slide, color=PURPLE):
        shape = slide.shapes.add_shape(MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height)
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        sp_tree = slide.shapes._spTree
        sp = shape._element
        sp_tree.remove(sp)
        sp_tree.insert(2, sp)

    def title(slide, text):
        box = slide.shapes.add_textbox(PInches(0.5), PInches(0.25), PInches(12.3), PInches(0.55))
        p = box.text_frame.paragraphs[0]
        p.text = text
        p.font.size = PPt(26)
        p.font.bold = True
        p.font.color.rgb = PURPLE

    def bullets_slide(slide, items, top=1.0):
        box = slide.shapes.add_textbox(PInches(0.7), PInches(top), PInches(12), PInches(5.8))
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = '•  ' + item
            p.font.size = PPt(18)
            p.font.color.rgb = DARK
            p.space_after = PPt(8)

    def add_picture_slide(slide, image_name, caption):
        title(slide, caption)
        path = FIG / image_name
        if path.exists():
            slide.shapes.add_picture(str(path), PInches(1.2), PInches(1.0), width=PInches(10.8))

    # 1 title
    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    box = s.shapes.add_textbox(PInches(0.8), PInches(1.4), PInches(11.7), PInches(4.5))
    tf = box.text_frame
    for i, (text, size, bold) in enumerate([
        ('COOP OPEN DAY DISCUSSIONS', 16, False),
        (PROJECT, 28, True),
        (PROJECT_AR, 18, False),
        ('', 10, False),
        (f'Student: {STUDENT}', 20, True),
        (f'Student ID: {SID}', 18, False),
        (f'Academic Advisor: {ADVISOR}', 18, False),
        (f'Training Organization: {EMPLOYER} — Hail', 18, False),
    ]):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = PPt(size)
        p.font.bold = bold
        p.font.color.rgb = WHITE

    # 2 org
    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Training Organization — stc')
    bullets_slide(s, [
        'Cooperative training employer: stc (Saudi Telecom Company), Hail site.',
        'Meetings and digital-product sessions supported professional learning.',
        'SmartCare AI applies this context to network quality measurement and mapping.',
        'Interface branding uses stc visual identity for the training prototype.',
    ])

    # photo slide
    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_picture_slide(s, 'fig01_stc_building.jpg', 'stc Training Site — Hail')

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Project Development Tasks')
    bullets_slide(s, [
        'Analyze Flask routes, templates and SQLite data model',
        'Verify auth, status speed test and bilingual UI',
        'Document heatmap aggregation with privacy thresholds',
        'Capture admin radar, digital twin and settings pages',
        'Prepare MR1–MR4 monthly reports and final documentation',
    ])

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Technical Experience')
    bullets_slide(s, [
        'Python Flask, SQLite, HTML, CSS, JavaScript',
        'REST APIs for auth, speed, heatmap, admin and AI assist',
        'PBKDF2 passwords, hashed sessions, cell-level privacy',
        'Leaflet maps, Chart.js dashboards, quality.json thresholds',
        'Arabic RTL / English LTR internationalization',
    ])

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Problem Statement')
    bullets_slide(s, [
        'Network quality varies by place and time.',
        'Exact GPS should not be published; aggregation must protect privacy.',
        'Operators need radar/twin views beyond a single speed number.',
        'Local demos must not be confused with certified WAN capacity tests.',
    ])

    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_picture_slide(s, 'fig03_architecture.png', 'System Architecture')

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Objectives')
    bullets_slide(s, [
        '1. Deliver bilingual SmartCare web pages for Hail users.',
        '2. Authenticate users and protect measurement sessions.',
        '3. Measure download, upload and HTTP latency on demand.',
        '4. Publish privacy-aware coverage heatmaps.',
        '5. Provide admin radar, digital twin and settings tools.',
        '6. Document architecture, pages and training evidence.',
    ])

    for img, cap in [
        ('fig09_home.png', 'System Interface — Home Dashboard'),
        ('fig10_login.png', 'System Interface — Authentication'),
        ('fig12_map.png', 'System Interface — Network Heatmap'),
        ('fig14_radar.png', 'System Interface — Outage Radar'),
        ('fig15_twin.png', 'System Interface — Digital Twin'),
    ]:
        s = prs.slides.add_slide(prs.slide_layouts[6])
        add_picture_slide(s, img, cap)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title(s, 'Conclusion and Results')
    bullets_slide(s, [
        'SmartCare AI unifies measurement, history, heatmap and admin tools.',
        'Implemented stack: Flask + SQLite + Leaflet + bilingual UI.',
        'Limitations: localhost ≠ public internet; AI/radar are assistive.',
        'Future: HTTPS WAN validation, stronger anti-abuse, field trials in Hail.',
    ])

    s = prs.slides.add_slide(prs.slide_layouts[6])
    bg(s)
    box = s.shapes.add_textbox(PInches(1), PInches(2.3), PInches(11), PInches(3))
    tf = box.text_frame
    p = tf.paragraphs[0]
    p.text = 'Thank You'
    p.font.size = PPt(48)
    p.font.bold = True
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = f'{STUDENT}  |  {SID}  |  SmartCare AI'
    p.font.size = PPt(22)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER
    p = tf.add_paragraph()
    p.text = f'Training Organization: {EMPLOYER} — Hail'
    p.font.size = PPt(18)
    p.font.color.rgb = WHITE
    p.alignment = PP_ALIGN.CENTER

    prs.save(OUT_PPT)
    print('Wrote', OUT_PPT)
    return OUT_PPT


if __name__ == '__main__':
    build_report()
    build_pptx()
    print('Done')
