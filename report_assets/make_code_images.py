# -*- coding: utf-8 -*-
"""Render code snippets as IDE-style PNG figures for Appendix D."""
from pathlib import Path
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch

OUT = Path(__file__).resolve().parent / 'figures'
OUT.mkdir(parents=True, exist_ok=True)

SNIPPETS = [
    (
        'code_fig_login_routes.png',
        'flask_app.py — Language switch and home route',
        """@app.get('/lang/<code>')
def set_lang(code):
    response = redirect(safe_next(request.args.get('next'), url_for('home')))
    set_lang_cookie(response, normalize_lang(code) or DEFAULT_LANG)
    return response

@app.get('/')
def home():
    return render_template('home.html')

@app.route('/login', methods=['GET', 'POST'])
def web_login():
    error = None
    mode = request.form.get('mode', 'login') if request.method == 'POST' \\
        else request.args.get('mode', 'login')
    # ... authenticate user, create session cookie ...
    return render_template('login.html', error=error, mode=mode)""",
    ),
    (
        'code_fig_core_cells.png',
        'core.py — Cell indexing and quality classification',
        """def cell_for(lat, lon):
    step = QUALITY['cell_degrees']
    return math.floor((lat + 1e-9) / step), math.floor((lon + 1e-9) / step)

def cell_id(y, x):
    return f'g1_{y}_{x}'

def classify(value, metric):
    a, b, c = QUALITY[metric]
    if metric == 'ping':
        return 'good' if value <= a else 'moderate' if value <= b \\
            else 'poor' if value <= c else 'very_poor'
    return 'very_poor' if value < a else 'poor' if value < b \\
        else 'moderate' if value < c else 'good'""",
    ),
    (
        'code_fig_schema.png',
        'core.py — Database schema (users and measurements)',
        """CREATE TABLE IF NOT EXISTS users(
  id TEXT PRIMARY KEY,
  phone TEXT UNIQUE NOT NULL,
  name TEXT NOT NULL,
  salt TEXT NOT NULL,
  password_hash TEXT NOT NULL,
  hash_iterations INTEGER NOT NULL DEFAULT 600000,
  is_admin INTEGER NOT NULL DEFAULT 0,
  created_at REAL NOT NULL DEFAULT 0);

CREATE TABLE IF NOT EXISTS network_measurements(
  id TEXT PRIMARY KEY,
  user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
  download_mbps REAL NOT NULL,
  upload_mbps REAL NOT NULL,
  ping_ms REAL NOT NULL,
  cell_y INTEGER, cell_x INTEGER,
  measurement_time REAL NOT NULL,
  session_id TEXT UNIQUE NOT NULL,
  hour_bucket INTEGER NOT NULL,
  UNIQUE(user_id, cell_y, cell_x, hour_bucket));""",
    ),
    (
        'code_fig_speed_api.png',
        'flask_app.py — Speed session API (excerpt)',
        """@app.post('/api/speed/sessions')
def create_speed_session():
    user = require_user()
    if not settings.speed_enabled and not settings.testing:
        raise _ApiError(403, 'Speed test is disabled on this server')
    session_id = secrets.token_urlsafe(16)
    # bind short-lived transfer session to authenticated user
    store_speed_session(session_id, user['id'])
    return jsonify({'session_id': session_id, 'enabled': True})

@app.get('/api/speed/download')
def speed_download():
    require_speed_session()
    size = min(int(request.args.get('size', MIB)), 2 * MIB)
    return Response(os.urandom(size), mimetype='application/octet-stream')""",
    ),
]


def render(path_name: str, title: str, code: str):
    lines = code.splitlines()
    n = max(len(lines), 8)
    fig_h = 1.15 + n * 0.28
    fig, ax = plt.subplots(figsize=(11.2, fig_h))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis('off')
    fig.patch.set_facecolor('#1E1E2E')

    # window chrome
    ax.add_patch(FancyBboxPatch((0.02, 0.02), 0.96, 0.96,
                                boxstyle='round,pad=0.01,rounding_size=0.02',
                                facecolor='#1E1E2E', edgecolor='#4F008C', linewidth=2,
                                transform=ax.transAxes))
    # title bar
    ax.add_patch(FancyBboxPatch((0.02, 0.88), 0.96, 0.10,
                                boxstyle='square,pad=0',
                                facecolor='#2A1061', edgecolor='none',
                                transform=ax.transAxes))
    ax.text(0.05, 0.93, '●  ●  ●', transform=ax.transAxes, color='#F87171',
            fontsize=10, va='center', fontfamily='DejaVu Sans')
    ax.text(0.18, 0.93, title, transform=ax.transAxes, color='#E9D5FF',
            fontsize=11, va='center', fontfamily='DejaVu Sans', fontweight='bold')

    y0 = 0.82
    for i, line in enumerate(lines):
        y = y0 - i * 0.075
        ax.text(0.04, y, f'{i+1:>2}', transform=ax.transAxes, color='#64748B',
                fontsize=9, fontfamily='DejaVu Sans Mono', va='top')
        # simple keyword coloring
        colored = line
        ax.text(0.09, y, colored, transform=ax.transAxes, color='#E2E8F0',
                fontsize=9.5, fontfamily='DejaVu Sans Mono', va='top')

    out = OUT / path_name
    fig.savefig(out, dpi=160, facecolor=fig.get_facecolor(), bbox_inches='tight', pad_inches=0.08)
    plt.close(fig)
    print('wrote', out)


if __name__ == '__main__':
    for item in SNIPPETS:
        render(*item)
    print('done')
