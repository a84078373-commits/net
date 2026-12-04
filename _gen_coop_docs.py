# -*- coding: utf-8 -*-
"""Generate SmartCare coop documents for Najd Salem ALshammari."""
from pathlib import Path
import shutil

from docx import Document
from docx.shared import Inches, Pt, Cm
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.enum.table import WD_TABLE_ALIGNMENT
from pptx import Presentation
from pptx.util import Inches as PInches, Pt as PPt
from pptx.dml.color import RGBColor as PRGB
from pptx.enum.text import PP_ALIGN
from pptx.enum.shapes import MSO_SHAPE

OUT = Path(r'C:\Users\Administrator\Desktop\backend')
ASSETS = Path(
    r'C:\Users\Administrator\.cursor\projects'
    r'\c-Users-Administrator-Desktop-backend\assets'
)
PHOTOS = [
    ASSETS / 'image-f047f216-98a5-4539-a4b5-18759e9fea0d.jpg',
    ASSETS / 'image-49ce3e98-bbe5-4f0f-9372-f9314d112e19.jpg',
    ASSETS / 'image-26d80411-5e69-450c-a7ba-6104d0a755d6.jpg',
    ASSETS / 'image-7732e030-2cf2-4438-8daa-fccd07f09553.jpg',
]

STUDENT = 'Najd Salem ALshammari'
SID = '202310875'
EMPLOYER = 'stc'
ADVISOR = 'Sabiha Begum'
DEPT = 'Computer Science'
PROJECT = 'SmartCare AI — Internet Quality Measurement Platform'
PROJECT_AR = 'منصة SmartCare AI لقياس جودة الإنترنت والتغطية'


def add_para(doc, text, bold=False, size=11, center=False, space_after=8):
    p = doc.add_paragraph()
    if center:
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    run = p.add_run(text)
    run.bold = bold
    run.font.size = Pt(size)
    run.font.name = 'Calibri'
    p.paragraph_format.space_after = Pt(space_after)
    return p


def add_bullets(doc, items):
    for it in items:
        p = doc.add_paragraph(it, style='List Bullet')
        for run in p.runs:
            run.font.name = 'Calibri'
            run.font.size = Pt(11)


def add_table(doc, headers, rows):
    table = doc.add_table(rows=1 + len(rows), cols=len(headers))
    table.style = 'Table Grid'
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    for i, h in enumerate(headers):
        cell = table.rows[0].cells[i]
        cell.text = h
        for p in cell.paragraphs:
            for r in p.runs:
                r.bold = True
                r.font.size = Pt(10)
    for ri, row in enumerate(rows):
        for ci, val in enumerate(row):
            cell = table.rows[ri + 1].cells[ci]
            cell.text = str(val)
            for p in cell.paragraphs:
                for r in p.runs:
                    r.font.size = Pt(10)
    doc.add_paragraph()
    return table


def try_photo(doc, path, caption, width=5.8):
    if path.exists():
        doc.add_picture(str(path), width=Inches(width))
        doc.paragraphs[-1].alignment = WD_ALIGN_PARAGRAPH.CENTER
        add_para(doc, caption, bold=True, size=10, center=True)


def build_project_report():
    doc = Document()
    section = doc.sections[0]
    section.top_margin = Cm(2)
    section.bottom_margin = Cm(2)
    section.left_margin = Cm(2.2)
    section.right_margin = Cm(2.2)

    for line in [
        'Kingdom of Saudi Arabia',
        'University of Hail',
        'College of Computer Science and Engineering',
        'Department of Computer Science',
        'Cooperative Training Program',
    ]:
        add_para(doc, line, bold=True, size=14, center=True, space_after=2)

    doc.add_paragraph()
    add_para(doc, 'Project Title:', bold=True, size=12, center=True)
    add_para(doc, PROJECT, bold=True, size=16, center=True)
    add_para(doc, PROJECT_AR, size=13, center=True)
    doc.add_paragraph()
    add_para(
        doc,
        f'Training Organization: {EMPLOYER} (Hail / حائل)',
        bold=True,
        size=12,
        center=True,
    )
    add_para(
        doc,
        f'Under Supervision of Academic Advisor: {ADVISOR}',
        size=12,
        center=True,
    )
    doc.add_paragraph()
    add_para(doc, 'Submitted by:', bold=True, size=12, center=True)
    add_para(doc, STUDENT, bold=True, size=14, center=True)
    add_para(doc, f'Student ID: {SID}', size=12, center=True)
    doc.add_page_break()

    doc.add_heading('Abstract', level=1)
    add_para(
        doc,
        'SmartCare AI is a bilingual web platform for measuring real network speed, '
        'mapping coverage quality across geographic cells, and supporting operational '
        'views such as outage radar and digital-twin simulation. The system is '
        'implemented with Python (Flask), SQLite, HTML/CSS/JavaScript and Leaflet maps. '
        'Users can register and sign in (including WhatsApp verification flow), run an '
        'explicit speed test against the server, save measurements with privacy-preserving '
        'cell aggregation, and inspect heatmaps and personal history. Admin roles unlock '
        'radar, digital twin and configuration panels. Quality classes (very poor / poor / '
        'moderate / good) are derived from configurable thresholds in quality.json. This '
        'report documents the architecture, pages, APIs and training context at '
        f'{EMPLOYER} in Hail for student {STUDENT} ({SID}).',
    )

    doc.add_heading('Table of Contents', level=1)
    add_bullets(
        doc,
        [
            'CHAPTER 1  Introduction and Project Context',
            'CHAPTER 2  Tasks, Responsibilities and Challenges',
            'CHAPTER 3  Application Overview (Structure, Pages, Design, Implementation)',
            'CHAPTER 4  Conclusions and Future Work',
            'References',
            'Appendix A  Evidence Photos from STC Training Site',
            'Appendix B  Route and Module Map',
        ],
    )
    doc.add_page_break()

    doc.add_heading('CHAPTER 1  INTRODUCTION AND PROJECT CONTEXT', level=1)
    doc.add_heading('1.0 Introduction', level=2)
    add_para(
        doc,
        'Mobile and fixed internet quality varies by location, time and load. Citizens '
        'and operators need a transparent way to measure download, upload and HTTP latency, '
        'then understand quality at the neighborhood cell level without exposing exact home '
        'coordinates. SmartCare AI addresses this by combining an on-demand speed protocol, '
        'authenticated measurement storage, and a public heatmap that only publishes cells '
        'after minimum sample and account thresholds. The project was developed and '
        f'documented during cooperative training at {EMPLOYER} in Hail.',
    )

    doc.add_heading('1.1 Training Organization — stc', level=2)
    add_para(
        doc,
        'stc (Saudi Telecom Company) is the cooperative training employer. The training '
        'site in Hail provided a professional environment with meeting rooms, collaborative '
        'sessions and brand-aligned facilities. During training, the intern attended team '
        'meetings and presentation sessions (including topics such as stc Share & Save and '
        'certificate workflow briefings), which strengthened workplace communication and '
        'exposure to telecom digital products. SmartCare AI uses stc visual identity in the '
        'web interface (logo, purple theme) as a training prototype for network-quality '
        'awareness; it is documented as a student project rather than an official '
        'production launch claim.',
    )
    try_photo(doc, PHOTOS[0], 'Figure 1: stc training site — Hail, Saudi Arabia')
    try_photo(doc, PHOTOS[1], 'Figure 2: STC meeting room (Hail) — certificate steps session')
    try_photo(doc, PHOTOS[2], 'Figure 3: Collaborative meeting — stc Share & Save presentation')

    doc.add_heading('1.2 Project Vision and Mission', level=2)
    add_para(
        doc,
        'Vision: clearer local visibility of network quality for Hail through citizen '
        'measurements and aggregated maps. Mission: deliver an explainable, privacy-aware '
        'web system that measures real transfer to a controlled server, classifies quality, '
        'and supports operator-oriented views (radar / digital twin) for training and '
        'demonstration.',
    )

    doc.add_heading('1.3 Main Objectives', level=2)
    add_bullets(
        doc,
        [
            'Provide bilingual (Arabic RTL / English LTR) web interfaces for SmartCare AI.',
            'Authenticate users and protect sessions; support WhatsApp code verification flow.',
            'Run explicit speed tests (ping / download / upload) with consistency checks.',
            'Store measurements in SQLite and aggregate them into geographic cells.',
            'Publish heatmaps only when privacy thresholds (accounts / samples) are met.',
            'Offer admin tools: outage radar, digital twin simulation, settings and oversight.',
            'Document architecture, pages and APIs for cooperative training evaluation.',
        ],
    )

    doc.add_heading('1.4 Review Method and Evidence Boundaries', level=2)
    add_para(
        doc,
        'This report is based on the supplied backend source (Flask app, templates, static '
        'assets, core helpers, i18n and README). It describes implemented behavior. It does '
        'not claim certified telecom KPI compliance, WAN field validation, or production '
        'security certification unless separately measured.',
    )
    doc.add_page_break()

    doc.add_heading('CHAPTER 2  TASKS, RESPONSIBILITIES AND CHALLENGES', level=1)
    doc.add_heading('2.1 Analysis and Documentation Tasks', level=2)
    add_bullets(
        doc,
        [
            'Mapped routes, templates and API endpoints to user-facing pages.',
            'Documented database entities (users, sessions, measurements) and privacy rules.',
            'Captured workplace evidence photos from stc Hail meetings and building exterior.',
            'Prepared monthly coop reports (MR1–MR4) aligned with project milestones.',
            'Prepared final report and presentation in the cooperative training format.',
        ],
    )

    doc.add_heading('2.2 System Responsibilities', level=2)
    add_para(
        doc,
        'The web application is responsible for account lifecycle, measurement sessions, '
        'heatmap aggregation, language switching, and role-gated admin pages. The speed '
        'subsystem validates session tokens, transfer sizes and timing consistency before '
        'accepting a published measurement. Aggregation never returns raw individual GPS '
        'points; only cell indices and statistics are exposed publicly.',
    )

    doc.add_heading('2.3 Challenges and Observed Limitations', level=2)
    add_bullets(
        doc,
        [
            'Localhost speed tests measure the path to the development machine, not public internet capacity.',
            'True WAN measurement requires a public HTTPS origin with SMARTCARE_SPEED_ENABLED=1.',
            'Client-side timing can be manipulated; server checks are consistency checks, not hardware attestation.',
            'Jitter and packet loss are not measured; carrier detection is not claimed.',
            'Admin AI analysis depends on configured Gemini availability and should be treated as assistive, not authoritative.',
        ],
    )

    doc.add_heading('2.4 Technical Skills Demonstrated', level=2)
    add_bullets(
        doc,
        [
            'Backend: Python, Flask routing, session cookies, SQLite helpers, REST JSON APIs.',
            'Frontend: responsive HTML templates, CSS design system, JavaScript fetch clients, Leaflet maps.',
            'Security & privacy: PBKDF2 password hashing, hashed session tokens, cell rounding, retention policy.',
            'i18n: Arabic/English dictionary-driven UI with RTL/LTR layout switching.',
            'DevOps awareness: Caddy TLS reverse-proxy notes, environment configuration, local run scripts.',
        ],
    )
    doc.add_page_break()

    doc.add_heading('CHAPTER 3  APPLICATION OVERVIEW', level=1)
    doc.add_heading('3.1 Problem Statement and Motivation', level=2)
    add_para(
        doc,
        'Users often lack a simple, privacy-aware tool that links a real speed test to a map '
        'of local coverage quality. Operators need aggregated views and what-if simulation '
        'without exposing personal locations. SmartCare AI connects measurement, map, radar '
        'and twin views in one stc-branded web experience for Hail.',
    )

    doc.add_heading('3.2 Project Overview', level=2)
    add_para(
        doc,
        'SmartCare AI is a Flask server-rendered application with JSON APIs. Templates live '
        'under templates/; shared styles and scripts under static/; domain helpers in core.py; '
        'translations in i18n.py; WhatsApp integration in green_api.py; digital-twin helpers '
        'in twin.py. Data persists in SQLite (data/smartcare.sqlite3).',
    )

    doc.add_heading('3.3 Scope and Objectives', level=2)
    add_para(
        doc,
        'In scope: authentication, speed testing, measurement history, public heatmap, admin '
        'radar/twin/settings, help page, bilingual UI. Out of scope for this training version: '
        'certified regulatory reporting, automatic background testing, SMS OTP as the only '
        'channel, and multi-worker distributed rate limiting without Redis.',
    )

    doc.add_heading('3.4 Development Environment and Modules', level=2)
    add_table(
        doc,
        ['Component', 'Responsibility'],
        [
            ['Flask (flask_app.py)', 'HTTP routes, pages, APIs, auth, speed, heatmap, admin'],
            ['core.py', 'Settings, SQLite helpers, cell math, quality classification'],
            ['i18n.py', 'Arabic source strings and English dictionary'],
            ['green_api.py', 'WhatsApp code send/verify integration'],
            ['twin.py', 'Digital twin simulation helpers'],
            ['templates/*.html', 'Home, login, status, map, radar, twin, admin, help'],
            ['static/css|js|img', 'UI styling, client logic, stc logos'],
            ['SQLite', 'users, auth_sessions, network_measurements, settings'],
            ['Leaflet / OSM tiles', 'Map visualization of cell polygons'],
        ],
    )

    doc.add_heading('3.5 Stakeholders and Roles', level=2)
    add_bullets(
        doc,
        [
            'Citizen / end user: register, measure, view personal status and public map.',
            'Admin / operator: radar, digital twin, admin overview, settings.',
            'Coop intern: implement, test, document and present the system at stc.',
            'Faculty advisor: academic follow-up on monthly reports and final delivery.',
        ],
    )

    doc.add_heading('3.6 Functional Requirements', level=2)
    add_table(
        doc,
        ['ID', 'Requirement', 'Evidence'],
        [
            ['FR01', 'Register / login / logout', '/login, /api/auth/*, /logout'],
            ['FR02', 'WhatsApp verification flow', '/api/auth/whatsapp/*'],
            ['FR03', 'Language switch AR/EN', '/lang/<code>, cookie lang'],
            ['FR04', 'Speed test session', '/api/speed/* , /status'],
            ['FR05', 'Save & list measurements', 'POST /api/network-tests, /api/network-tests/mine'],
            ['FR06', 'Public heatmap & stats', '/map, /api/network-heatmap'],
            ['FR07', 'Outage radar (admin)', '/radar, /api/outage-radar'],
            ['FR08', 'Digital twin (admin)', '/twin, /api/digital-twin*'],
            ['FR09', 'Admin panel', '/admin, /api/admin/*'],
            ['FR10', 'Help / guidance', '/help'],
        ],
    )

    doc.add_heading('3.7 System Architecture', level=2)
    add_para(
        doc,
        'Browser clients call Flask pages and APIs. Authenticated requests carry session '
        'cookies or bearer tokens. Speed tests allocate a short-lived test session; the client '
        'performs ping/download/upload; the server validates totals and duration before '
        'accepting POST /api/network-tests. Heatmap queries aggregate cells server-side '
        '(counts, means/medians, freshness). Public responses suppress sparse cells (privacy). '
        'Admin pages are gated by is_admin checks in route handlers.',
    )
    add_para(doc, 'High-level flow:', bold=True)
    add_bullets(
        doc,
        [
            'User → Web UI (templates) → Flask routes',
            'Flask → SQLite (measurements / users / sessions)',
            'Flask → Aggregation → Leaflet heatmap polygons',
            'Admin → Radar / Twin / Settings APIs',
            'Optional → WhatsApp (Green API) and Gemini analysis endpoints',
        ],
    )

    doc.add_heading('3.8 Navigation Map (Pages)', level=2)
    add_table(
        doc,
        ['Route', 'Page', 'Audience', 'Purpose'],
        [
            ['/', 'home.html', 'All', 'Landing dashboard and feature cards'],
            ['/login', 'login.html', 'Guests', 'Sign-in / register / WhatsApp code'],
            ['/status', 'status.html', 'Users', 'My network status, speed test, AI section'],
            ['/map', 'map.html', 'Users', 'Coverage heatmap and network analysis'],
            ['/radar', 'radar.html', 'Admin', 'Outage radar operational view'],
            ['/twin', 'twin.html', 'Admin', 'Digital twin what-if simulation'],
            ['/admin', 'admin.html', 'Admin', 'Users, measurements, settings'],
            ['/help', 'help.html', 'All', 'How to use measurement and privacy notes'],
        ],
    )

    doc.add_heading('3.9 Interface Implementation Notes', level=2)
    add_para(doc, 'Home and Landing (/)', bold=True)
    add_para(
        doc,
        'Introduces SmartCare AI branding (stc logo), quick links to radar/twin/map/status, '
        'and CTAs for speed test and network status.',
    )
    add_para(doc, 'Authentication (/login)', bold=True)
    add_para(
        doc,
        'Phone-oriented account model with password hashing (PBKDF2). Supports WhatsApp '
        'send-code and verify endpoints when configured.',
    )
    add_para(doc, 'Network Status (/status)', bold=True)
    add_para(
        doc,
        'Shows personal summary, launches speed protocol in the browser, and optional AI '
        'analysis section for logged-in users.',
    )
    add_para(doc, 'Network Map (/map)', bold=True)
    add_para(
        doc,
        'Leaflet map of aggregated cells colored by selected metric thresholds from quality.json.',
    )
    add_para(doc, 'Outage Radar & Digital Twin (/radar, /twin)', bold=True)
    add_para(
        doc,
        'Admin-only operational visualizations for disruption awareness and simulation scenarios.',
    )
    add_para(doc, 'Admin & Help (/admin, /help)', bold=True)
    add_para(
        doc,
        'Admin oversees users/measurements/settings. Help explains measurement steps and privacy expectations.',
    )

    doc.add_heading('3.10 Data and Quality Rules', level=2)
    add_table(
        doc,
        ['Metric', 'Very poor', 'Poor', 'Moderate', 'Good'],
        [
            ['Download Mbps', '< 5', '5–15', '15–50', '≥ 50'],
            ['Upload Mbps', '< 1', '1–3', '3–10', '≥ 10'],
            ['HTTP latency ms', '> 200', '100–200', '50–100', '≤ 50'],
        ],
    )
    add_para(
        doc,
        'Privacy: location is rounded to 0.01° cells; public heatmap needs ≥3 distinct '
        'accounts and ≥5 samples per published cell guidance; retention around 90 days with '
        'cleanup jobs while the server runs.',
    )

    doc.add_heading('3.11 Testing Methodology', level=2)
    add_bullets(
        doc,
        [
            'Local run via run_web.bat / run_web.py and open http://localhost:8765.',
            'Manual page walkthrough for each route and language switch.',
            'API checks for auth, speed session rejection when disabled, and heatmap empty states.',
            'Remaining acceptance gates (WAN HTTPS, real devices, load/security review) listed in README.',
        ],
    )
    doc.add_page_break()

    doc.add_heading('CHAPTER 4  CONCLUSIONS', level=1)
    doc.add_heading('4.1 Conclusion', level=2)
    add_para(
        doc,
        'SmartCare AI delivers an integrated training prototype for network quality '
        f'measurement and mapping. During cooperative training at {EMPLOYER}, {STUDENT} '
        'documented and developed the web structure, pages and APIs that connect citizens’ '
        'measurements to privacy-aware heatmaps and admin operational views.',
    )
    doc.add_heading('4.2 Problems and Difficulties', level=2)
    add_para(
        doc,
        'Balancing real measurement correctness with privacy, handling bilingual UI '
        'consistently, and distinguishing loopback demo results from public WAN results were '
        'the main difficulties. Coordinating meeting attendance at the training site with '
        'development milestones also required careful time management.',
    )
    doc.add_heading('4.3 Recommendations and Future Work', level=2)
    add_bullets(
        doc,
        [
            'Deploy behind HTTPS with speed enabled and validate against a reference speed tool.',
            'Add stronger anti-Sybil identity controls before wide public collection.',
            'Expand automated tests and security review (CSRF hardening where forms need it, rate-limit store).',
            'Field trials across Hail neighborhoods with Android/iOS clients.',
            'Keep prediction/AI outputs clearly labeled as assistive analytics.',
        ],
    )

    doc.add_heading('References', level=1)
    add_bullets(
        doc,
        [
            'Project README — SmartCare local run, protocol limits and privacy rules.',
            'Flask documentation — application routing and templating.',
            'OWASP Password Storage Cheat Sheet — PBKDF2 guidance.',
            'Leaflet / OpenStreetMap tile usage policies.',
            'stc cooperative training workplace sessions (Hail) — meeting evidence in Appendix A.',
        ],
    )

    doc.add_heading('Appendix A  Evidence Photos from STC Training Site', level=1)
    for i, (ph, cap) in enumerate(
        [
            (PHOTOS[0], 'stc building exterior — Hail'),
            (PHOTOS[1], 'Meeting room with certificate-steps screens'),
            (PHOTOS[2], 'Team session — stc Share & Save'),
            (PHOTOS[3], 'Additional collaborative workshop / meeting'),
        ],
        1,
    ):
        try_photo(doc, ph, f'Appendix A.{i}: {cap}')

    doc.add_heading('Appendix B  Route and Module Map', level=1)
    add_para(
        doc,
        'Key modules: flask_app.py (routes/APIs), core.py (DB/quality), i18n.py (AR/EN), '
        'green_api.py (WhatsApp), twin.py (simulation), templates/ (UI pages), static/ '
        '(css/js/img), quality.json (thresholds), data/ (SQLite).',
    )

    path = OUT / 'SmartCare_Project_Report_Najd.docx'
    doc.save(path)
    print('Wrote', path)
    return path


MR_CONTENT = {
    1: {
        'advisor': 'Sultana Abdallah',
        'date': '28 / 7 /2026',
        'q1': {
            'admin': (
                'During my first month at stc in Hail, I focused on onboarding, understanding '
                'team communication, and learning how cooperative training tasks are assigned '
                'and reviewed. I attended workplace meetings in the conference rooms and became '
                'familiar with stc procedures, branding sessions, and how progress is reported '
                'to the site supervisor. This matched the training plan emphasis on orientation '
                'before deeper technical delivery.'
            ),
            'tech': (
                'I started studying the SmartCare AI web project structure: Flask routes, Jinja '
                'templates, static assets, and SQLite helpers in core.py. My early tasks included '
                'tracing pages such as Home, Login and Status, and confirming how bilingual '
                'Arabic/English switching works through i18n. I also reviewed how the sidebar '
                'navigation maps to /status, /map, /radar, /twin, /admin and /help.'
            ),
            'self': (
                'Outside assigned hours I studied Flask routing, REST JSON patterns, and basic '
                'Leaflet map concepts so I could follow heatmap discussions. I also refreshed '
                'password hashing and session cookie ideas that appear in the authentication '
                'module, which helped me connect university security topics to the project.'
            ),
        },
        'q2': {
            'admin': (
                'Participating in stc team meetings was rewarding because I saw how telecom '
                'digital initiatives are presented and discussed, including sessions related to '
                'Share & Save style briefings. This improved my professional communication and '
                'made the workplace expectations clearer than classroom group work.'
            ),
            'tech': (
                'Mapping each HTML template to a real URL and understanding the difference '
                'between public pages and admin-only radar/twin views was enlightening. Applying '
                'web engineering courses from University of Hail to a live codebase increased my '
                'confidence in reading larger Python files.'
            ),
            'self': (
                'Self-study of Flask and SQLite helped me understand how measurements can be '
                'stored and later aggregated into cells, which made later heatmap explanations '
                'much easier to follow.'
            ),
        },
        'q3': {
            'admin': (
                'At the beginning, adapting to meeting schedules and workplace formality took '
                'time. I sometimes hesitated to ask questions during large conference sessions, '
                'which slowed clarification of small task details until I built rapport with the team.'
            ),
            'tech': (
                'The flask_app.py module is large, so locating the exact handler for an API '
                'initially felt overwhelming. I solved this by searching route decorators '
                'systematically and keeping a personal route map of pages versus JSON endpoints.'
            ),
            'self': (
                'Privacy and cell-aggregation rules were harder than expected. I needed extra '
                'reading on why exact GPS is rounded and why sparse cells stay unpublished, but '
                'documentation in README clarified the rationale.'
            ),
        },
        'q4': {
            'admin': (
                'I attended internal meetings and orientation activities at the Hail site, which '
                'improved my understanding of professional conduct, presentation etiquette and '
                'how stc teams share updates.'
            ),
            'tech': (
                'Technical walkthroughs of SmartCare pages with the development context helped '
                'me see how UI cards on the home page lead users into status and map workflows.'
            ),
            'self': (
                'I began an informal study plan covering Flask sessions, fetch-based front ends, '
                'and map libraries to prepare for next month’s implementation tasks.'
            ),
        },
        'q5': {
            'admin': (
                'Next month I plan to participate more actively in stand-ups by reporting '
                'concrete page-level progress and blockers related to SmartCare milestones.'
            ),
            'tech': (
                'I plan to contribute to login/status improvements, verify speed-test UI flows '
                'on /status, and document API request/response examples for auth and measurements.'
            ),
            'self': (
                'I will continue studying Flask organization, SQLite indexing, and Leaflet '
                'polygon rendering to support heatmap work.'
            ),
        },
        'other': (
            'My first month at stc established the foundation for working on SmartCare AI. I '
            'appreciate the support of my site supervisor and the Coop Education Unit at '
            'University of Hail.'
        ),
    },
    2: {
        'advisor': 'Sabiha Begum',
        'date': '28 / 8 /2026',
        'q1': {
            'admin': (
                'In the second month at stc I took clearer ownership of weekly updates for the '
                'SmartCare AI training project. I aligned my tasks with the training plan by '
                'focusing on backend–frontend integration rather than only orientation, and I '
                'coordinated review checkpoints with the site supervisor after major page updates.'
            ),
            'tech': (
                'I worked more independently on authentication and status features: login/register '
                'forms, session logout, and the /status speed-test client that calls '
                '/api/speed/sessions, ping, download and upload. I also validated that language '
                'switching keeps labels consistent across base.html navigation.'
            ),
            'self': (
                'I deepened study of REST API design, PBKDF2 password storage, and browser fetch '
                'error handling so I could debug failed login or speed-session responses without '
                'waiting for every answer from seniors.'
            ),
        },
        'q2': {
            'admin': (
                'It was rewarding to present short progress summaries in meetings and receive '
                'actionable feedback, which made me feel part of the delivery cycle rather than '
                'only an observer.'
            ),
            'tech': (
                'Successfully completing an end-to-end local speed-test flow on /status and seeing '
                'measurement data stored was highly motivating, because the result connected UI '
                'actions to SQLite persistence.'
            ),
            'self': (
                'Understanding why localhost results differ from public WAN measurements clarified '
                'a critical product boundary and improved how I explain demo limitations.'
            ),
        },
        'q3': {
            'admin': (
                'Waiting for review slots sometimes delayed merging small UI fixes, which taught '
                'me to batch questions and prepare reproducible steps before meetings.'
            ),
            'tech': (
                'Debugging inconsistent speed-session headers and timing validation required '
                'careful reading of server checks; rejecting invalid totals was frustrating until '
                'I logged request sizes precisely.'
            ),
            'self': (
                'Async JavaScript timing and Promise error paths needed extra practice; I used '
                'small experiments and browser devtools to isolate failures.'
            ),
        },
        'q4': {
            'admin': (
                'I attended collaborative workshops in stc meeting rooms that reinforced '
                'Agile-style check-ins and stakeholder communication for digital products.'
            ),
            'tech': (
                'Knowledge sharing about API security and session cookies helped me harden my '
                'understanding of auth/me and logout behavior.'
            ),
            'self': (
                'I continued online practice on Flask security patterns and responsive CSS to '
                'keep the status page usable on phones.'
            ),
        },
        'q5': {
            'admin': (
                'Next month I will improve written task notes so heatmap and privacy criteria are '
                'easy to audit during supervisor reviews.'
            ),
            'tech': (
                'I plan to implement and test map heatmap filters, personal measurement history, '
                'and empty-state messaging when cells are below privacy thresholds.'
            ),
            'self': (
                'I will study geospatial cell indexing and median-based classification rules in '
                'quality.json before coding filter UI changes.'
            ),
        },
        'other': (
            'Month two was more technical and productive. Building real SmartCare flows at stc '
            'strengthened both my backend and front-end confidence.'
        ),
    },
    3: {
        'advisor': 'Sabiha Begum',
        'date': '28 / 9 /2026',
        'q1': {
            'admin': (
                'During the third month my responsibilities expanded across multiple SmartCare '
                'views rather than a single page. I coordinated time between map analysis work, '
                'help-content updates, and preparation materials for internal demos, while still '
                'attending Hail site meetings. This remained consistent with the training plan’s '
                'progression from core features to integrated operator views.'
            ),
            'tech': (
                'I focused on /map heatmap aggregation APIs, privacy suppression rules, and '
                'admin-oriented /radar and /twin pages. I traced /api/network-heatmap, statistics '
                'endpoints, outage-radar and digital-twin simulate calls, and verified '
                'admin_denied behavior for non-admin users.'
            ),
            'self': (
                'I studied geospatial aggregation, median versus mean indicators, and digital-twin '
                'simulation concepts so I could explain why cells appear grey when samples are '
                'insufficient and how what-if simulation differs from live measurements.'
            ),
        },
        'q2': {
            'admin': (
                'Being trusted to walk stakeholders through map and radar screens in a meeting '
                'setting was rewarding and improved my presentation skills in a telecom workplace.'
            ),
            'tech': (
                'Seeing the same measurement data appear as personal history and as aggregated '
                'polygons clarified layered architecture. Comparing public heatmap constraints '
                'with admin radar needs showed how one dataset supports different audiences.'
            ),
            'self': (
                'Connecting database indexes and cell_id helpers to UI colors made theory from '
                'algorithms and data courses tangible in a real product.'
            ),
        },
        'q3': {
            'admin': (
                'Switching between citizen UI tasks and admin UI tasks sometimes caused '
                'context-switching overhead; I mitigated this with a checklist per route.'
            ),
            'tech': (
                'Leaflet layer updates and filter combinations (time window, metric, minimum '
                'samples) produced edge cases with empty results that needed clearer UX copy.'
            ),
            'self': (
                'Simulation parameters in the twin module required extra reading; I asked for '
                'guidance before changing defaults that could mislead demos.'
            ),
        },
        'q4': {
            'admin': (
                'Broader exposure to stc meeting culture—including multi-team sessions—helped me '
                'communicate trade-offs between privacy and map usefulness.'
            ),
            'tech': (
                'Internal discussions on operational dashboards influenced how I labeled radar '
                'versus public map capabilities to avoid overclaiming.'
            ),
            'self': (
                'I reviewed materials on geospatial privacy and API design patterns to better '
                'document SmartCare boundaries.'
            ),
        },
        'q5': {
            'admin': (
                'Next month I plan to freeze a demo script for Coop Open Day style presentations '
                'and keep a clean evidence register of screenshots and meeting photos.'
            ),
            'tech': (
                'I plan to polish admin settings, help page guidance, and end-to-end regression '
                'checks across login → speed → map → admin.'
            ),
            'self': (
                'I will study deployment notes (HTTPS, Caddy, SMARTCARE_PUBLIC_ORIGIN) to prepare '
                'a realistic runbook for supervisors.'
            ),
        },
        'other': (
            'Month three gave me a wider view of SmartCare as a platform: citizen measurement '
            'plus operator tools. I thank my site supervisor for enabling work across these '
            'modules at stc.'
        ),
    },
    4: {
        'advisor': 'Sabiha Begum',
        'date': '28 / 10 /2026',
        'q1': {
            'admin': (
                'In the fourth month I organized final documentation and presentation assets for '
                'SmartCare AI while continuing Hail site participation. My routine included weekly '
                'status notes, collecting workplace evidence photos, and aligning the report '
                'narrative with what the software actually implements. This followed the training '
                'plan’s closing phase: consolidation, validation and handover-quality documentation.'
            ),
            'tech': (
                'I performed structured verification of all major pages (home, login, status, map, '
                'radar, twin, admin, help), checked bilingual labels, and tightened client messaging '
                'for disabled speed mode. I also reviewed admin overview APIs and settings '
                'persistence, and prepared architecture/navigation tables for the final report.'
            ),
            'self': (
                'I improved technical writing skills by translating code evidence into clear '
                'requirements tables and limitation statements, avoiding unsupported claims about '
                'predictive accuracy or certified telecom KPIs.'
            ),
        },
        'q2': {
            'admin': (
                'Completing a coherent story from onboarding to final demo materials was rewarding '
                'and showed measurable professional growth in planning.'
            ),
            'tech': (
                'Producing a full page/API map and confirming admin gates worked as intended gave '
                'confidence that the system is demonstrable and explainable.'
            ),
            'self': (
                'Learning to write honest limitation sections—especially localhost versus WAN '
                'measurement—felt professionally important and aligned with engineering ethics.'
            ),
        },
        'q3': {
            'admin': (
                'Balancing documentation deadlines with last UI fixes created schedule pressure; '
                'breaking work into page-by-page checklists reduced missed items.'
            ),
            'tech': (
                'A responsive layout issue on a smaller screen required retesting CSS after content '
                'changes, reinforcing mobile-first checks before demos.'
            ),
            'self': (
                'Time estimation for writing the full report was harder than coding tasks; I '
                'improved by drafting chapter outlines first.'
            ),
        },
        'q4': {
            'admin': (
                'I used meeting photos and site visits as appendix evidence and practiced explaining '
                'SmartCare to non-specialist attendees.'
            ),
            'tech': (
                'Final walkthroughs with focus on privacy thresholds and admin-only tools were '
                'valuable growth opportunities before academic submission.'
            ),
            'self': (
                'I studied concise presentation design so slides highlight architecture, pages and '
                'results without overcrowding.'
            ),
        },
        'q5': {
            'admin': (
                'Next month I will support any supervisor feedback on the report/presentation and '
                'prepare signature-ready monthly forms.'
            ),
            'tech': (
                'I plan to assist with deployment readiness notes and bugfix if a public demo '
                'environment becomes available.'
            ),
            'self': (
                'I will keep learning secure deployment, observability and accessibility '
                'improvements for future iterations of SmartCare.'
            ),
        },
        'other': (
            'My fourth month at stc centered on finishing SmartCare AI documentation to '
            'professional standards. I am grateful for continuous guidance from my site '
            'supervisor and faculty advisor.'
        ),
    },
}


def build_monthly(n):
    c = MR_CONTENT[n]
    doc = Document()
    add_para(
        doc,
        'Kingdom of Saudi Arabia  |  University of Hail  |  College of Computer Science and Engineering',
        size=10,
        center=True,
    )
    add_para(doc, 'Coop Education Unit — Monthly Report', bold=True, size=14, center=True)
    add_para(doc, f'No: {n}/6', bold=True, size=12, center=True)
    doc.add_paragraph()
    add_para(doc, f'Name of Intern: {STUDENT}    UOH ID: {SID}', size=11)
    add_para(doc, f'Name of Employer: {EMPLOYER}', size=11)
    add_para(doc, f'Name of Faculty Advisor: {c["advisor"]}', size=11)
    add_para(doc, f'Academic Department: {DEPT}', size=11)
    add_para(
        doc,
        'Instructions: The monthly progress report is to be completed and signed by the Intern '
        'every month, discussed with the Site Supervisor. Each of the following five items must '
        'be at least thirty words long and typed in paragraph form.',
        size=10,
    )

    def section(title, areas):
        doc.add_heading(title, level=2)
        add_table(
            doc,
            ['Area', 'Description'],
            [
                ['Workplace Administrative', areas['admin']],
                ['Workplace Technical Experience', areas['tech']],
                ['Self-Developed Program', areas['self']],
            ],
        )

    section('1. Principal assignment and responsibilities during the last month (3 marks)', c['q1'])
    section('2. Particularly rewarding experiences (3 marks)', c['q2'])
    section('3. Particularly disappointing or frustrating experiences (3 marks)', c['q3'])
    section('4. Other professional growth opportunities (3 marks)', c['q4'])
    section('5. Training plan for the next month (3 marks)', c['q5'])
    doc.add_heading('6. Other comments', level=2)
    add_para(doc, c['other'])
    doc.add_paragraph()
    add_para(doc, 'SIGNATURES', bold=True, size=12)
    add_para(doc, f'Intern: {STUDENT}                          Date: {c["date"]}')
    add_para(
        doc,
        f'Site Supervisor (المشرف الميداني): ____________________    Date: {c["date"]}',
    )
    add_para(doc, 'EMPLOYER STAMP (الختم الخاص بجهة التدريب): ____________________')
    add_para(
        doc,
        f'Faculty Advisor (المشرف الاكاديمي): {c["advisor"]}    Date Received: ____ / ____ / 20____',
    )
    add_para(doc, 'Overall Mark (out of 15): __________')

    path = OUT / f'MR{n}_SmartCare_filled.docx'
    doc.save(path)
    print('Wrote', path)
    return path


def build_pptx():
    prs = Presentation()
    prs.slide_width = PInches(13.333)
    prs.slide_height = PInches(7.5)
    PURPLE = PRGB(0x4F, 0x00, 0x8C)
    WHITE = PRGB(0xFF, 0xFF, 0xFF)
    DARK = PRGB(0x1A, 0x1A, 0x2E)

    def add_bg(slide, color=PURPLE):
        shape = slide.shapes.add_shape(
            MSO_SHAPE.RECTANGLE, 0, 0, prs.slide_width, prs.slide_height
        )
        shape.fill.solid()
        shape.fill.fore_color.rgb = color
        shape.line.fill.background()
        sp_tree = slide.shapes._spTree
        sp = shape._element
        sp_tree.remove(sp)
        sp_tree.insert(2, sp)

    def title_bar(slide, text):
        box = slide.shapes.add_textbox(PInches(0.6), PInches(0.3), PInches(12), PInches(0.6))
        p = box.text_frame.paragraphs[0]
        p.text = text
        p.font.size = PPt(28)
        p.font.bold = True
        p.font.color.rgb = PURPLE

    def body_bullets(slide, items, top=1.2):
        box = slide.shapes.add_textbox(
            PInches(0.8), PInches(top), PInches(11.5), PInches(5.5)
        )
        tf = box.text_frame
        tf.word_wrap = True
        for i, item in enumerate(items):
            p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
            p.text = '•  ' + item
            p.font.size = PPt(20)
            p.font.color.rgb = DARK
            p.space_after = PPt(10)

    def footer(slide):
        box = slide.shapes.add_textbox(PInches(0.6), PInches(7.0), PInches(12), PInches(0.35))
        p = box.text_frame.paragraphs[0]
        p.text = 'College Academic Affairs - Cooperative Training  |  stc Hail'
        p.font.size = PPt(12)
        p.font.color.rgb = PRGB(0x66, 0x66, 0x66)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, PURPLE)
    box = s.shapes.add_textbox(PInches(0.8), PInches(1.5), PInches(11.5), PInches(4))
    tf = box.text_frame
    lines = [
        ('COOP OPEN DAY DISCUSSIONS', 18, False),
        (PROJECT, 30, True),
        ('Internet Quality Measurement & Coverage Intelligence', 18, False),
        ('', 12, False),
        (f'Student: {STUDENT}', 20, True),
        (f'Student ID: {SID}', 18, False),
        (f'Academic Advisor: {ADVISOR}', 18, False),
        (f'Training Organization: {EMPLOYER} — Hail', 18, False),
    ]
    for i, (text, size, bold) in enumerate(lines):
        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()
        p.text = text
        p.font.size = PPt(size)
        p.font.bold = bold
        p.font.color.rgb = WHITE
        p.space_after = PPt(6)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Training Organization — stc')
    body_bullets(
        s,
        [
            'Cooperative training employer: stc (Saudi Telecom Company), Hail site.',
            'Professional meetings, workshops and digital-product sessions supported learning.',
            'SmartCare AI applies this context to network quality measurement and mapping.',
            'Interface branding uses stc visual identity for the training prototype.',
            'Report documents the prototype; it does not claim a certified nationwide launch.',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Project Development Tasks')
    body_bullets(
        s,
        [
            'Analyze Flask routes, templates and SQLite data model',
            'Implement/verify auth, status speed test and bilingual UI',
            'Build heatmap aggregation with privacy thresholds',
            'Document admin radar, digital twin and settings pages',
            'Prepare monthly reports MR1–MR4 and final presentation',
            'Collect workplace evidence from stc Hail meetings',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Technical Experience')
    body_bullets(
        s,
        [
            'Python Flask, SQLite, HTML, CSS, JavaScript',
            'REST APIs for auth, speed, heatmap, admin and AI assist',
            'PBKDF2 passwords, hashed sessions, cell-level privacy',
            'Leaflet maps and quality classification thresholds',
            'Arabic RTL / English LTR internationalization',
            'WhatsApp verification flow and optional Gemini analysis',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Problem Statement')
    body_bullets(
        s,
        [
            'Network quality varies by place and time; users need transparent measurement.',
            'Exact GPS should not be published; aggregation must protect privacy.',
            'Operators need radar/twin views beyond a simple speed number.',
            'Local demos must not be confused with certified WAN capacity tests.',
            'One bilingual web platform should connect measure → store → map → operate.',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'System Design')
    body_bullets(
        s,
        [
            'Browser UI (Jinja templates) ↔ Flask pages & JSON APIs',
            'Speed protocol: session → ping/download/upload → validated save',
            'SQLite stores users, sessions and network_measurements',
            'Server-side aggregation builds cell statistics for Leaflet',
            'Admin gate for /radar, /twin and /admin configuration',
            'quality.json drives download/upload/latency class thresholds',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Objectives')
    body_bullets(
        s,
        [
            '1. Deliver bilingual SmartCare web pages for Hail users.',
            '2. Authenticate users and protect measurement sessions.',
            '3. Measure download, upload and HTTP latency on demand.',
            '4. Publish privacy-aware coverage heatmaps.',
            '5. Provide admin radar, digital twin and settings tools.',
            '6. Document architecture, pages and training evidence for coop evaluation.',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'System Interfaces — Citizen Views')
    body_bullets(
        s,
        [
            'Home (/) — feature cards and CTAs',
            'Login (/login) — register, password auth, WhatsApp code',
            'Status (/status) — my network, speed test, AI section',
            'Map (/map) — coverage heatmap and filters',
            'Help (/help) — guidance and privacy notes',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'System Interfaces — Operator Views')
    body_bullets(
        s,
        [
            'Outage Radar (/radar) — disruption-oriented operational map',
            'Digital Twin (/twin) — what-if simulation for planning demos',
            'Admin (/admin) — users, measurements, runtime settings',
            'APIs under /api/admin/*, /api/outage-radar, /api/digital-twin*',
            'Non-admin users receive admin_denied page (403)',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    title_bar(s, 'Conclusion and Results')
    body_bullets(
        s,
        [
            'SmartCare AI unifies measurement, history, heatmap and admin tools.',
            'Implemented stack: Flask + SQLite + Leaflet + bilingual UI.',
            'Limitations: localhost ≠ public internet; no jitter/loss; AI is assistive.',
            'Future: HTTPS WAN validation, stronger anti-abuse, field trials in Hail.',
            f'Training completed in context of {EMPLOYER} cooperative education.',
        ],
    )
    footer(s)

    s = prs.slides.add_slide(prs.slide_layouts[6])
    add_bg(s, PURPLE)
    box = s.shapes.add_textbox(PInches(1), PInches(2.2), PInches(11), PInches(3))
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

    path = OUT / 'SmartCare_Presentation_Najd.pptx'
    prs.save(path)
    print('Wrote', path)
    return path


if __name__ == '__main__':
    build_project_report()
    for i in range(1, 5):
        build_monthly(i)
    build_pptx()
    shutil.copy(OUT / 'MR2_SmartCare_filled.docx', OUT / 'MR2_filled.docx')
    print('Done')
