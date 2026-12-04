# -*- coding: utf-8 -*-
"""Fill ALjowhara.pptx template with SmartCare content (new wording)."""
from __future__ import annotations

import shutil
from pathlib import Path

from pptx import Presentation
from pptx.enum.shapes import MSO_SHAPE_TYPE

ROOT = Path(r'C:\Users\Administrator\Desktop\backend')
TEMPLATE = ROOT / 'ALjowhara.pptx'
OUT = ROOT / 'SmartCare_Presentation_Najd.pptx'
FIG = ROOT / 'report_assets' / 'figures'

STUDENT = 'Najd Salem ALshammari'
SID = '202310875'
ADVISOR = 'Sabiha Begum'
EMPLOYER = 'stc'


def set_shape_text(shape, text: str) -> None:
    if not shape.has_text_frame:
        return
    tf = shape.text_frame
    # Keep first paragraph formatting; clear extras
    if not tf.paragraphs:
        return
    # Collect style from first run if any
    first_p = tf.paragraphs[0]
    font_name = None
    font_size = None
    bold = None
    color = None
    if first_p.runs:
        r0 = first_p.runs[0]
        font_name = r0.font.name
        font_size = r0.font.size
        bold = r0.font.bold
        try:
            color = r0.font.color.rgb
        except Exception:
            color = None

    lines = text.split('\n')
    # Clear all paragraphs text
    for p in tf.paragraphs:
        for r in p.runs:
            r.text = ''
        if p.text:
            p.clear()

    # Write into existing paragraphs or create via text assignment on first
    def apply_run(paragraph, value):
        if paragraph.runs:
            paragraph.runs[0].text = value
            run = paragraph.runs[0]
        else:
            run = paragraph.add_run()
            run.text = value
        if font_name:
            run.font.name = font_name
        if font_size:
            run.font.size = font_size
        if bold is not None:
            run.font.bold = bold
        if color is not None:
            try:
                run.font.color.rgb = color
            except Exception:
                pass
        # remove extra runs
        while len(paragraph.runs) > 1:
            paragraph._p.remove(paragraph.runs[-1]._r)

    apply_run(tf.paragraphs[0], lines[0] if lines else '')
    # additional lines
    for i, line in enumerate(lines[1:], start=1):
        if i < len(tf.paragraphs):
            apply_run(tf.paragraphs[i], line)
        else:
            p = tf.add_paragraph()
            # copy alignment from first
            p.alignment = first_p.alignment
            apply_run(p, line)

    # blank leftover paragraphs
    for i in range(len(lines), len(tf.paragraphs)):
        for r in tf.paragraphs[i].runs:
            r.text = ''


def replace_picture(shape, image_path: Path) -> None:
    if not image_path.exists():
        print('missing image', image_path)
        return
    # Update image part blob through relationship
    blip = shape._element.xpath('.//a:blip')
    if not blip:
        print('no blip in', shape.name)
        return
    embed = blip[0].get(
        '{http://schemas.openxmlformats.org/officeDocument/2006/relationships}embed'
    )
    if not embed:
        print('no embed', shape.name)
        return
    part = shape.part.related_part(embed)
    part.blob = image_path.read_bytes()
    print('replaced', shape.name, '->', image_path.name)


def pictures(slide):
    return [sh for sh in slide.shapes if sh.shape_type == MSO_SHAPE_TYPE.PICTURE]


def text_shapes(slide):
    return [sh for sh in slide.shapes if sh.has_text_frame and (sh.text or '').strip()]


def main():
    shutil.copy2(TEMPLATE, OUT)
    prs = Presentation(str(OUT))

    # ---------- SLIDE 1: Title ----------
    s = prs.slides[0]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'COOP OPEN DAY DISCUSSIONS':
            set_shape_text(sh, 'COOP OPEN DAY DISCUSSIONS')
        elif t == 'FleetCast':
            set_shape_text(sh, 'SmartCare AI')
        elif 'Vehicle Failure' in t:
            set_shape_text(sh, 'Internet Quality Measurement Platform')
        elif t == 'Student Name':
            set_shape_text(sh, 'Student Name')
        elif 'ALjowhara' in t:
            set_shape_text(sh, STUDENT)
        elif t == 'Student ID':
            set_shape_text(sh, 'Student ID')
        elif t == '202206106':
            set_shape_text(sh, SID)
        elif t == 'Academic Supervisor':
            set_shape_text(sh, 'Academic Supervisor')
        elif 'Kawthar' in t or 'Dr.' in t:
            set_shape_text(sh, ADVISOR)
        elif 'Training Organization' in t:
            set_shape_text(sh, f'Training Organization: {EMPLOYER} (Hail)')
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')

    # Replace top-right emblem with stc logo if present
    pics = pictures(s)
    # pics[0]=bg, pics[1]=top-left uni, last often top-right
    if len(pics) >= 3:
        replace_picture(pics[-1], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 2: Training Organization ----------
    s = prs.slides[1]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t.startswith('Training Organization') and len(t) < 40:
            set_shape_text(sh, 'Training Organization')
        elif 'Ministry of Transport' in t or 'cooperative training organization' in t:
            set_shape_text(
                sh,
                'stc (Saudi Telecom Company) hosted this cooperative training in Hail.\n\n'
                'The placement focused on digital services, collaborative-world teamwork, and '
                'telecom-oriented product thinking. Meeting rooms and collaborative sessions '
                'provided context for building SmartCare AI as a network-quality prototype.\n\n'
                'SmartCare AI uses this training setting to demonstrate transparent speed '
                'measurement, privacy-aware coverage maps, and operator views such as radar '
                'and digital twin.',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')

    pics = pictures(s)
    # Replace content photos (not bg/logos): typically larger mid-right images
    content_pics = sorted(
        [
            p
            for p in pics
            if p.width > 2000000
            and p.height > 1000000
            and p.top > 1000000
            and not (p.left == 0 and p.top == 0)
        ],
        key=lambda p: p.top,
    )
    if len(content_pics) >= 1:
        replace_picture(content_pics[0], FIG / 'fig01_stc_building.jpg')
    if len(content_pics) >= 2:
        replace_picture(content_pics[1], FIG / 'fig02_stc_meeting_room.jpg')
    # corner logo
    corner = [p for p in pics if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 3: Tasks ----------
    s = prs.slides[2]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if 'Project Development Tasks' in t:
            set_shape_text(sh, 'Project Development Tasks')
        elif 'documentation covers' in t or 'Reviewing vehicle' in t or 'tasks:' in t.lower():
            set_shape_text(
                sh,
                'The cooperative work on SmartCare AI covered these activities:\n'
                'Mapping Flask routes, templates and SQLite entities\n'
                'Verifying login, speed testing and bilingual navigation\n'
                'Modeling architecture and workflows with PlantUML\n'
                'Capturing live interface evidence from the running system\n'
                'Documenting privacy rules for geographic cell aggregation\n'
                'Preparing the final report, appendices and this presentation',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 4: Technical ----------
    s = prs.slides[3]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if 'Technical Experience' in t:
            set_shape_text(sh, 'Technical Experience')
        elif 'Technical areas' in t or 'PHP' in t or 'FleetCast' in t:
            set_shape_text(
                sh,
                'Technical areas demonstrated by SmartCare AI include:\n'
                'Python Flask, SQLite, HTML, CSS and JavaScript\n'
                'REST APIs for authentication, speed tests and heatmaps\n'
                'PBKDF2 password hashing with hashed session tokens\n'
                'Leaflet maps, Chart.js dashboards and bilingual i18n\n'
                'PlantUML design models and explainable quality thresholds\n'
                'Admin tools: outage radar, digital twin and settings',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 5: Problem ----------
    s = prs.slides[4]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'Problem Statement':
            set_shape_text(sh, 'Problem Statement')
        elif 'Fleet monitoring' in t or 'main challenges' in t:
            set_shape_text(
                sh,
                'Network quality cannot be judged from a single speed number. The main challenges are:',
            )
        elif 'Combining vehicle' in t or 'Comparing inspection' in t or 'Identifying the factors' in t:
            set_shape_text(
                sh,
                'Linking real measurements to location without exposing exact homes\n'
                'Comparing coverage quality across neighborhood cells in Hail\n'
                'Explaining why a cell is classified weak, moderate or good\n'
                'Giving operators radar and twin views beyond citizen dashboards\n'
                'Presenting bilingual results in one coherent web platform',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 6: System Design ----------
    s = prs.slides[5]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'System Design':
            set_shape_text(sh, 'System Design')
        elif 'PHP and MySQL' in t or 'risk engine' in t:
            set_shape_text(
                sh,
                'Flask and SQLite connect citizen measurements to privacy-aware aggregation and operator tools.',
            )
        elif t.startswith('Inputs:'):
            set_shape_text(
                sh,
                'Inputs: download, upload, HTTP latency, coarse location and authenticated session context',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')

    # Replace main design picture with PlantUML architecture
    # Never touch full-slide background (Picture 1 at 0,0 covering whole slide)
    design_pics = sorted(
        [
            p
            for p in pictures(s)
            if p.width > 5000000
            and p.top > 1000000
            and p.height < 8000000
            and not (p.left == 0 and p.top == 0)
        ],
        key=lambda p: p.width,
        reverse=True,
    )
    if design_pics:
        replace_picture(design_pics[0], FIG / 'fig03_architecture.png')
    else:
        print('WARN: no design picture found on slide 6')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 7: Objectives ----------
    s = prs.slides[6]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'Objectives':
            set_shape_text(sh, 'Objectives')
        elif t.startswith('1.') or 'Consolidate vehicle' in t:
            set_shape_text(
                sh,
                '1. Deliver bilingual SmartCare pages for Hail users.\n'
                '2. Authenticate accounts and protect measurement sessions.\n'
                '3. Run on-demand download, upload and latency tests.\n'
                '4. Publish privacy-aware coverage heatmaps by cell.\n'
                '5. Provide admin radar, digital twin and settings panels.\n'
                '6. Document PlantUML design, interfaces and code evidence.',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 8: Interfaces 1 ----------
    s = prs.slides[7]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'System Interfaces':
            set_shape_text(sh, 'System Interfaces')
        elif t == 'Home Page':
            set_shape_text(sh, 'Home Dashboard')
        elif t == 'Fleet Dashboard':
            set_shape_text(sh, 'Authentication Page')
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')

    iface = sorted(
        [p for p in pictures(s) if p.width > 4000000 and p.top > 1000000],
        key=lambda p: p.left,
    )
    if len(iface) >= 1:
        replace_picture(iface[0], FIG / 'fig09_home.png')
    if len(iface) >= 2:
        replace_picture(iface[1], FIG / 'fig10_login.png')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 9: Interfaces 2 ----------
    s = prs.slides[8]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'System Interfaces':
            set_shape_text(sh, 'System Interfaces')
        elif 'Prediction' in t:
            set_shape_text(sh, 'Network Heatmap')
        elif 'Cost' in t or 'Downtime' in t:
            set_shape_text(sh, 'Outage Radar')
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')

    iface = sorted(
        [p for p in pictures(s) if p.width > 4000000 and p.top > 1000000],
        key=lambda p: p.left,
    )
    if len(iface) >= 1:
        replace_picture(iface[0], FIG / 'fig12_map.png')
    if len(iface) >= 2:
        replace_picture(iface[1], FIG / 'fig14_radar.png')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 10: Conclusion ----------
    s = prs.slides[9]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if 'Conclusion' in t:
            set_shape_text(sh, 'Conclusion and Results')
        elif 'FleetCast provides' in t or 'Future priorities' in t or 'prediction engine' in t:
            set_shape_text(
                sh,
                'SmartCare AI brings together authenticated measurement, personal status, '
                'coverage heatmaps, outage radar and digital-twin views in one bilingual platform.\n\n'
                'Quality classes follow explicit thresholds in quality.json; they are explainable '
                'rules, not a trained machine-learning claim.\n\n'
                'Next steps: public HTTPS WAN validation, stronger anti-abuse controls, and '
                'field trials across Hail with real devices.',
            )
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    # ---------- SLIDE 11: Thank you ----------
    s = prs.slides[10]
    for sh in s.shapes:
        if not sh.has_text_frame:
            continue
        t = (sh.text or '').strip()
        if t == 'Thank You':
            set_shape_text(sh, 'Thank You')
        elif 'ALjowhara' in t or 'FleetCast' in t or '|' in t:
            set_shape_text(sh, f'{STUDENT}  |  {SID}  |  SmartCare AI')
        elif 'College Academic Affairs' in t:
            set_shape_text(sh, 'College Academic Affairs - Cooperative Training')
    corner = [p for p in pictures(s) if p.left > 14000000 and p.top < 500000]
    if corner:
        replace_picture(corner[0], FIG / 'cover_stc_logo.png')

    prs.save(str(OUT))
    print('Saved', OUT)

    # Verify
    prs2 = Presentation(str(OUT))
    for i, slide in enumerate(prs2.slides, 1):
        texts = [sh.text.strip()[:70] for sh in slide.shapes if sh.has_text_frame and sh.text.strip()]
        print(f'Slide {i}:', ' || '.join(texts[:4]))


if __name__ == '__main__':
    main()
