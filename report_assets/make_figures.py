# -*- coding: utf-8 -*-
"""Generate UML-style figures for SmartCare coop report."""
from pathlib import Path
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, FancyArrowPatch, Circle, Ellipse, Rectangle
import textwrap

OUT = Path(__file__).resolve().parent / 'figures'
OUT.mkdir(parents=True, exist_ok=True)

PURPLE = '#4F008C'
PURPLE2 = '#6B21A8'
TEAL = '#0F766E'
ORANGE = '#C2410C'
BLUE = '#1D4ED8'
GRAY = '#334155'
LIGHT = '#F8FAFC'
BOX = '#EDE9FE'
BOX2 = '#DBEAFE'
BOX3 = '#DCFCE7'
BOX4 = '#FEF3C7'


def save(fig, name):
    path = OUT / name
    fig.savefig(path, dpi=160, bbox_inches='tight', facecolor='white')
    plt.close(fig)
    print('wrote', path)


def rounded(ax, x, y, w, h, text, fc=BOX, ec=PURPLE, fontsize=9, weight='bold'):
    box = FancyBboxPatch(
        (x, y), w, h, boxstyle='round,pad=0.02,rounding_size=0.08',
        linewidth=1.6, edgecolor=ec, facecolor=fc,
    )
    ax.add_patch(box)
    ax.text(x + w / 2, y + h / 2, text, ha='center', va='center',
            fontsize=fontsize, color=GRAY, fontweight=weight, wrap=True)


def arrow(ax, x1, y1, x2, y2, color=GRAY):
    ax.annotate(
        '', xy=(x2, y2), xytext=(x1, y1),
        arrowprops=dict(arrowstyle='->', color=color, lw=1.5),
    )


def fig_architecture():
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    ax.set_title('Figure 3: SmartCare System Architecture', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    rounded(ax, 0.4, 6.2, 3.2, 1.2, 'Browser Client\nHTML / CSS / JS\nLeaflet Maps', BOX2, BLUE)
    rounded(ax, 4.4, 6.2, 3.2, 1.2, 'Flask Web + JSON API\nflask_app.py\nRoutes & Auth', BOX, PURPLE)
    rounded(ax, 8.4, 6.2, 3.2, 1.2, 'SQLite Database\nusers / sessions\nmeasurements', BOX3, TEAL)

    rounded(ax, 0.4, 4.0, 3.2, 1.4, 'Citizen Pages\n/, /login, /status\n/map, /help', BOX2, BLUE)
    rounded(ax, 4.4, 4.0, 3.2, 1.4, 'Core Services\ncore.py · i18n.py\nspeed · heatmap · AI', BOX, PURPLE)
    rounded(ax, 8.4, 4.0, 3.2, 1.4, 'Admin Pages\n/radar · /twin\n/admin settings', BOX4, ORANGE)

    rounded(ax, 0.4, 1.5, 3.2, 1.4, 'Integrations\nWhatsApp (Green API)\nGemini analysis', '#FCE7F3', '#BE185D')
    rounded(ax, 4.4, 1.5, 3.2, 1.4, 'Quality Engine\nquality.json thresholds\ncell aggregation', BOX3, TEAL)
    rounded(ax, 8.4, 1.5, 3.2, 1.4, 'Privacy Controls\n0.01° cells\nmin accounts/samples', BOX4, ORANGE)

    arrow(ax, 3.6, 6.8, 4.4, 6.8)
    arrow(ax, 7.6, 6.8, 8.4, 6.8)
    arrow(ax, 6.0, 6.2, 6.0, 5.4)
    arrow(ax, 2.0, 4.0, 2.0, 2.9)
    arrow(ax, 6.0, 4.0, 6.0, 2.9)
    arrow(ax, 10.0, 4.0, 10.0, 2.9)
    save(fig, 'fig03_architecture.png')


def fig_usecase():
    fig, ax = plt.subplots(figsize=(12, 8))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 9)
    ax.axis('off')
    ax.set_title('Figure 4: Use Case Diagram', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    # actors
    for x, y, label in [(1.2, 7.2, 'Citizen'), (1.2, 4.5, 'Admin'), (1.2, 1.8, 'System')]:
        ax.add_patch(Circle((x, y + 0.55), 0.28, fill=False, ec=PURPLE, lw=2))
        ax.plot([x, x], [y + 0.27, y - 0.35], color=PURPLE, lw=2)
        ax.plot([x - 0.35, x + 0.35], [y + 0.05, y + 0.05], color=PURPLE, lw=2)
        ax.plot([x, x - 0.25], [y - 0.35, y - 0.85], color=PURPLE, lw=2)
        ax.plot([x, x + 0.25], [y - 0.35, y - 0.85], color=PURPLE, lw=2)
        ax.text(x, y - 1.15, label, ha='center', fontsize=10, fontweight='bold', color=PURPLE)

    system = FancyBboxPatch((3.2, 0.6), 8.2, 7.8, boxstyle='round,pad=0.02,rounding_size=0.1',
                            fill=False, ec=PURPLE, lw=2, linestyle='--')
    ax.add_patch(system)
    ax.text(7.3, 8.15, 'SmartCare AI', ha='center', fontsize=11, fontweight='bold', color=PURPLE)

    cases = [
        (5.0, 7.4, 'Register / Login'),
        (8.5, 7.4, 'Switch Language'),
        (5.0, 6.1, 'Run Speed Test'),
        (8.5, 6.1, 'Save Measurement'),
        (5.0, 4.8, 'View Heatmap'),
        (8.5, 4.8, 'View My Status'),
        (5.0, 3.5, 'Outage Radar'),
        (8.5, 3.5, 'Digital Twin'),
        (5.0, 2.2, 'Admin Settings'),
        (8.5, 2.2, 'Manage Users'),
        (6.75, 1.1, 'Aggregate Cells / Enforce Privacy'),
    ]
    for x, y, t in cases:
        e = Ellipse((x, y), 2.6, 0.85, facecolor=BOX, edgecolor=PURPLE, lw=1.4)
        ax.add_patch(e)
        ax.text(x, y, t, ha='center', va='center', fontsize=8, color=GRAY, fontweight='bold')

    # links
    links = [
        (1.5, 7.5, 3.7, 7.4), (1.5, 7.3, 3.7, 6.1), (1.5, 7.1, 3.7, 4.8), (1.5, 6.9, 7.2, 4.8),
        (1.5, 4.7, 3.7, 3.5), (1.5, 4.5, 7.2, 3.5), (1.5, 4.3, 3.7, 2.2), (1.5, 4.1, 7.2, 2.2),
        (1.5, 2.0, 5.4, 1.1),
    ]
    for a in links:
        ax.plot([a[0], a[2]], [a[1], a[3]], color='#94A3B8', lw=1)
    save(fig, 'fig04_usecase.png')


def fig_er():
    fig, ax = plt.subplots(figsize=(12, 7.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    ax.set_title('Figure 5: Database Entity Relationship Diagram', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    def entity(x, y, w, h, title, fields, fc=BOX):
        ax.add_patch(Rectangle((x, y), w, h, facecolor=fc, edgecolor=PURPLE, lw=1.6))
        ax.add_patch(Rectangle((x, y + h - 0.45), w, 0.45, facecolor=PURPLE, edgecolor=PURPLE, lw=1.6))
        ax.text(x + w / 2, y + h - 0.22, title, ha='center', va='center', color='white', fontsize=9, fontweight='bold')
        ax.text(x + 0.12, y + h - 0.7, '\n'.join(fields), ha='left', va='top', fontsize=7.5, family='monospace', color=GRAY)

    entity(0.3, 5.0, 3.4, 2.5, 'users', [
        'PK id', 'phone UNIQUE', 'name', 'salt', 'password_hash',
        'hash_iterations', 'is_admin', 'created_at',
    ])
    entity(4.3, 5.2, 3.4, 2.3, 'auth_sessions', [
        'PK token_hash', 'FK user_id', 'expires',
    ], BOX2)
    entity(8.3, 5.0, 3.4, 2.5, 'network_measurements', [
        'PK id', 'FK user_id', 'download/upload/ping',
        'cell_y, cell_x', 'accuracy_m', 'connection_type',
        'measurement_time', 'published flags',
    ], BOX3)
    entity(0.3, 1.2, 3.4, 2.6, 'service_complaints', [
        'PK id', 'FK user_id', 'cell_y, cell_x',
        'category', 'message', 'created_at',
    ], BOX4)
    entity(4.3, 1.2, 3.4, 2.6, 'alert_subscriptions', [
        'PK id', 'FK user_id', 'cell_y, cell_x',
        'channel', 'active', 'created_at',
    ], BOX2)
    entity(8.3, 1.2, 3.4, 2.6, 'app_settings / whatsapp_otps', [
        'settings: key, value', 'otps: phone, code_hash',
        'expires, attempts',
    ], '#FCE7F3')

    arrow(ax, 3.7, 6.2, 4.3, 6.2)
    arrow(ax, 3.7, 5.8, 8.3, 6.5)
    arrow(ax, 2.0, 5.0, 2.0, 3.8)
    arrow(ax, 3.7, 5.4, 4.3, 3.8)
    ax.text(6, 0.4, '1 user — N sessions / measurements / complaints / subscriptions',
            ha='center', fontsize=9, color=GRAY, style='italic')
    save(fig, 'fig05_er.png')


def fig_speed_sequence():
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    ax.set_title('Figure 6: Speed Test & Save Measurement Sequence', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    actors = [(1.5, 'User'), (4.5, 'Browser /status'), (7.5, 'Flask API'), (10.5, 'SQLite')]
    for x, name in actors:
        ax.add_patch(FancyBboxPatch((x - 0.9, 7.1), 1.8, 0.55, boxstyle='round,pad=0.02',
                                    facecolor=BOX, edgecolor=PURPLE, lw=1.5))
        ax.text(x, 7.35, name, ha='center', va='center', fontsize=8, fontweight='bold', color=PURPLE)
        ax.plot([x, x], [0.6, 7.1], color='#CBD5E1', lw=1.2, linestyle='--')

    steps = [
        (6.6, 1.5, 4.5, 'Open status & start test'),
        (5.9, 4.5, 7.5, 'POST /api/speed/sessions'),
        (5.2, 7.5, 4.5, 'session token'),
        (4.5, 4.5, 7.5, 'GET ping / download'),
        (3.8, 4.5, 7.5, 'POST upload chunks'),
        (3.1, 4.5, 7.5, 'POST /api/network-tests'),
        (2.4, 7.5, 10.5, 'validate + INSERT measurement'),
        (1.7, 10.5, 7.5, 'ok / cell stats'),
        (1.0, 7.5, 4.5, 'show result + map link'),
    ]
    for y, x1, x2, label in steps:
        ax.annotate('', xy=(x2, y), xytext=(x1, y),
                    arrowprops=dict(arrowstyle='->', color=BLUE if x2 > x1 else TEAL, lw=1.4))
        mid = (x1 + x2) / 2
        ax.text(mid, y + 0.15, label, ha='center', fontsize=7.5, color=GRAY)
    save(fig, 'fig06_speed_sequence.png')


def fig_heatmap_workflow():
    fig, ax = plt.subplots(figsize=(12, 5.5))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 5)
    ax.axis('off')
    ax.set_title('Figure 7: Heatmap Aggregation & Privacy Workflow', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    steps = [
        (0.3, 'Raw\nmeasurement\n+ coarse location', BOX2),
        (2.7, 'Round to\n0.01° cell\n(cell_y, cell_x)', BOX),
        (5.1, 'Aggregate\ncount / median\nper cell', BOX3),
        (7.5, 'Privacy gate\n≥3 accounts\n≥5 samples', BOX4),
        (9.9, 'Publish\ncolored polygon\nor grey / hide', '#FCE7F3'),
    ]
    for i, (x, text, fc) in enumerate(steps):
        rounded(ax, x, 1.6, 2.0, 2.0, text, fc, PURPLE, fontsize=8)
        if i < len(steps) - 1:
            arrow(ax, x + 2.05, 2.6, steps[i + 1][0] - 0.05, 2.6, PURPLE)
    ax.text(6, 0.6, 'Freshness: cells older than ~72h appear stale (grey). Public API never returns raw GPS rows.',
            ha='center', fontsize=9, color=GRAY, style='italic')
    save(fig, 'fig07_heatmap_workflow.png')


def fig_navigation():
    fig, ax = plt.subplots(figsize=(12, 7))
    ax.set_xlim(0, 12)
    ax.set_ylim(0, 8)
    ax.axis('off')
    ax.set_title('Figure 8: Navigation Map', fontsize=14, fontweight='bold', color=PURPLE, pad=12)

    rounded(ax, 4.5, 6.6, 3.0, 0.9, 'Home  /', BOX, PURPLE, 11)
    pages = [
        (0.4, 4.6, '/login', BOX2),
        (3.3, 4.6, '/status', BOX2),
        (6.2, 4.6, '/map', BOX3),
        (9.1, 4.6, '/help', BOX2),
        (1.8, 2.0, '/radar\n(admin)', BOX4),
        (5.0, 2.0, '/twin\n(admin)', BOX4),
        (8.2, 2.0, '/admin\n(admin)', BOX4),
    ]
    for x, y, t, fc in pages:
        rounded(ax, x, y, 2.4, 1.2, t, fc, PURPLE, 10)
        arrow(ax, 6.0, 6.6, x + 1.2, y + 1.2)
    for x in [1.8, 5.0, 8.2]:
        arrow(ax, 7.4, 4.6, x + 1.2, 3.2, ORANGE)
    ax.text(6, 0.5, 'Admin routes return admin_denied.html (403) for non-admin users.',
            ha='center', fontsize=9, color=GRAY, style='italic')
    save(fig, 'fig08_navigation.png')


def fig_quality_chart():
    fig, ax = plt.subplots(figsize=(10, 5))
    cats = ['Very poor', 'Poor', 'Moderate', 'Good']
    colors = ['#DC2626', '#F97316', '#EAB308', '#16A34A']
    # illustrative midpoint markers for download classes
    vals = [2.5, 10, 32.5, 70]
    bars = ax.bar(cats, vals, color=colors, edgecolor='white', width=0.65)
    ax.set_ylabel('Download Mbps (illustrative band centers)')
    ax.set_title('Figure — Quality classes (download) from quality.json', fontsize=13, fontweight='bold', color=PURPLE)
    ax.set_ylim(0, 90)
    for b, label in zip(bars, ['<5', '5–15', '15–50', '≥50']):
        ax.text(b.get_x() + b.get_width() / 2, b.get_height() + 2, label, ha='center', fontsize=9, color=GRAY)
    ax.spines['top'].set_visible(False)
    ax.spines['right'].set_visible(False)
    save(fig, 'fig_quality_classes.png')


if __name__ == '__main__':
    fig_architecture()
    fig_usecase()
    fig_er()
    fig_speed_sequence()
    fig_heatmap_workflow()
    fig_navigation()
    fig_quality_chart()
    print('all figures done')
