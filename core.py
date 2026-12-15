"""Shared SmartCare settings, database, and quality helpers."""
from __future__ import annotations

import hashlib
import json
import math
import os
import secrets
import sqlite3
import time
from contextlib import contextmanager, suppress
from dataclasses import dataclass
from pathlib import Path

ROOT = Path(__file__).parent
QUALITY = json.loads((ROOT / 'quality.json').read_text(encoding='utf-8'))
MIB = 1024 * 1024

# Admin-saved runtime secrets that must survive redeploys when a persistent disk exists.
RUNTIME_SECRET_KEYS = (
    'ai_provider',
    'openai_api_key',
    'gemini_api_key',
    'green_api_enabled',
    'green_api_url',
    'green_api_id_instance',
    'green_api_token_instance',
)


def default_openai_api_key() -> str:
    """Env wins; admin DB override is applied by callers. Empty means unset."""
    return (
        os.getenv('SMARTCARE_OPENAI_API_KEY')
        or os.getenv('OPENAI_API_KEY')
        or os.getenv('SMARTCARE_GEMINI_API_KEY')
        or ''
    ).strip()


def default_openai_model() -> str:
    """Fast + strong default for network analysis; override via env."""
    return (os.getenv('SMARTCARE_OPENAI_MODEL') or 'gpt-4o-mini').strip() or 'gpt-4o-mini'


# Backward-compatible alias used by older imports.
def default_gemini_api_key() -> str:
    return default_openai_api_key()


@dataclass
class Settings:
    db: str = str(ROOT / 'data' / 'smartcare.sqlite3')
    public_origin: str = ''
    speed_enabled: bool = False
    testing: bool = False
    cors_origins: tuple = ('http://localhost:8080', 'http://127.0.0.1:8080')
    secret_key: str = os.getenv('SMARTCARE_SECRET', 'smartcare-dev-secret-change-me')
    carto_api_key: str = ''


def cell_for(lat, lon):
    step = QUALITY['cell_degrees']
    return math.floor((lat + 1e-9) / step), math.floor((lon + 1e-9) / step)


def cell_id(y, x):
    return f'g1_{y}_{x}'


def cell_bounds(y, x):
    step = QUALITY['cell_degrees']
    return [round(x * step, 6), round(y * step, 6), round((x + 1) * step, 6), round((y + 1) * step, 6)]


def classify(value, metric):
    a, b, c = QUALITY[metric]
    if metric == 'ping':
        return 'good' if value <= a else 'moderate' if value <= b else 'poor' if value <= c else 'very_poor'
    return 'very_poor' if value < a else 'poor' if value < b else 'moderate' if value < c else 'good'


def _dir_writable(path: Path) -> bool:
    try:
        path.mkdir(parents=True, exist_ok=True, mode=0o700)
        probe = path / '.smartcare_write_probe'
        probe.write_text('ok', encoding='utf-8')
        probe.unlink(missing_ok=True)
        return True
    except OSError:
        return False


def resolve_db_path() -> str:
    """Prefer a persistent Render disk so admin keys survive GitHub redeploys."""
    explicit = (os.getenv('SMARTCARE_DB') or '').strip()
    if explicit:
        return explicit
    # Render persistent disk mount (Starter+). Keep secrets/settings across deploys.
    for candidate in (Path('/var/data'), Path('/data')):
        if candidate.exists() and _dir_writable(candidate):
            return str(candidate / 'smartcare.sqlite3')
    # On Render without an explicit mount, still target /var/data so attaching a
    # disk later keeps the same path (and vault) without code changes.
    if (os.getenv('RENDER') or os.getenv('RENDER_SERVICE_ID') or '').strip():
        render_data = Path('/var/data')
        if _dir_writable(render_data):
            return str(render_data / 'smartcare.sqlite3')
    return str(ROOT / 'data' / 'smartcare.sqlite3')


def runtime_secrets_path(db_path: str | Path) -> Path:
    """JSON vault stored next to the DB (same persistent volume when available)."""
    return Path(db_path).resolve().with_name('smartcare_runtime_secrets.json')


def load_runtime_secrets(db_path: str | Path) -> dict[str, str]:
    path = runtime_secrets_path(db_path)
    try:
        raw = json.loads(path.read_text(encoding='utf-8'))
    except (OSError, json.JSONDecodeError, TypeError):
        return {}
    if not isinstance(raw, dict):
        return {}
    out: dict[str, str] = {}
    for key in RUNTIME_SECRET_KEYS:
        val = raw.get(key)
        if isinstance(val, str):
            out[key] = val
    return out


def save_runtime_secrets(db_path: str | Path, values: dict[str, str]) -> bool:
    """Atomically persist admin secrets beside the DB. Returns True on success."""
    path = runtime_secrets_path(db_path)
    current = load_runtime_secrets(db_path)
    for key, value in values.items():
        if key in RUNTIME_SECRET_KEYS and isinstance(value, str):
            current[key] = value
    payload = {k: current.get(k, '') for k in RUNTIME_SECRET_KEYS}
    try:
        path.parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        tmp = path.with_suffix('.tmp')
        tmp.write_text(json.dumps(payload, ensure_ascii=False, indent=2), encoding='utf-8')
        with suppress(OSError):
            os.chmod(tmp, 0o600)
        tmp.replace(path)
        with suppress(OSError):
            os.chmod(path, 0o600)
        return True
    except OSError:
        return False


def load_settings(**overrides) -> Settings:
    # Prefer explicit env; on Render use RENDER_EXTERNAL_URL so speed test works
    # without manually setting SMARTCARE_PUBLIC_ORIGIN in the dashboard.
    public_origin = (os.getenv('SMARTCARE_PUBLIC_ORIGIN') or '').strip().rstrip('/')
    if not public_origin:
        public_origin = (os.getenv('RENDER_EXTERNAL_URL') or '').strip().rstrip('/')

    speed_flag = os.getenv('SMARTCARE_SPEED_ENABLED')
    if speed_flag is None or speed_flag == '':
        # Auto-enable when a public HTTPS origin is known (e.g. Render).
        speed_enabled = public_origin.startswith('https://')
    else:
        speed_enabled = speed_flag == '1'

    default_cors = 'http://localhost:8080,http://127.0.0.1:8080'
    if public_origin:
        default_cors = f'{default_cors},{public_origin}'
    cors_origins = tuple(
        part.strip()
        for part in os.getenv('SMARTCARE_CORS', default_cors).split(',')
        if part.strip()
    )

    base = Settings(
        db=resolve_db_path(),
        public_origin=public_origin,
        speed_enabled=speed_enabled,
        cors_origins=cors_origins,
        secret_key=os.getenv('SMARTCARE_SECRET', Settings.secret_key),
        carto_api_key=(os.getenv('SMARTCARE_CARTO_API_KEY') or '').strip(),
    )
    for key, value in overrides.items():
        setattr(base, key, value)
    return base


class Database:
    def __init__(self, path):
        Path(path).parent.mkdir(parents=True, exist_ok=True, mode=0o700)
        self.path = path
        with self.connect() as db:
            db.executescript(
                '''
              PRAGMA journal_mode=WAL;
              CREATE TABLE IF NOT EXISTS users(id TEXT PRIMARY KEY, phone TEXT UNIQUE NOT NULL, name TEXT NOT NULL, salt TEXT NOT NULL, password_hash TEXT NOT NULL, hash_iterations INTEGER NOT NULL DEFAULT 600000, is_admin INTEGER NOT NULL DEFAULT 0, created_at REAL NOT NULL DEFAULT 0);
              CREATE TABLE IF NOT EXISTS auth_sessions(token_hash TEXT PRIMARY KEY, user_id TEXT REFERENCES users(id) ON DELETE CASCADE, expires REAL NOT NULL);
              CREATE TABLE IF NOT EXISTS app_settings(key TEXT PRIMARY KEY, value TEXT NOT NULL, updated_at REAL NOT NULL);
              CREATE TABLE IF NOT EXISTS network_measurements(
                id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                download_mbps REAL NOT NULL, upload_mbps REAL NOT NULL, ping_ms REAL NOT NULL,
                jitter_ms REAL, packet_loss_percent REAL, connection_type TEXT NOT NULL, connection_source TEXT NOT NULL,
                carrier_name TEXT, carrier_source TEXT, cell_y INTEGER, cell_x INTEGER, location_accuracy_m REAL,
                measurement_time REAL NOT NULL, created_at REAL NOT NULL, test_status TEXT NOT NULL,
                server_id TEXT NOT NULL, session_id TEXT UNIQUE NOT NULL, hour_bucket INTEGER NOT NULL);
              CREATE INDEX IF NOT EXISTS measurement_geo_time ON network_measurements(cell_y,cell_x,measurement_time);
              CREATE INDEX IF NOT EXISTS measurement_time ON network_measurements(measurement_time);
              CREATE TABLE IF NOT EXISTS service_complaints(
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                cell_y INTEGER,
                cell_x INTEGER,
                category TEXT NOT NULL DEFAULT 'outage',
                severity INTEGER NOT NULL DEFAULT 2,
                note TEXT,
                created_at REAL NOT NULL
              );
              CREATE INDEX IF NOT EXISTS complaints_geo_time ON service_complaints(cell_y,cell_x,created_at);
              CREATE INDEX IF NOT EXISTS complaints_time ON service_complaints(created_at);
              CREATE TABLE IF NOT EXISTS alert_subscriptions(
                id TEXT PRIMARY KEY,
                user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                cell_y INTEGER NOT NULL,
                cell_x INTEGER NOT NULL,
                channel TEXT NOT NULL DEFAULT 'inapp',
                active INTEGER NOT NULL DEFAULT 1,
                created_at REAL NOT NULL,
                UNIQUE(user_id, cell_y, cell_x, channel)
              );
              CREATE INDEX IF NOT EXISTS alert_subs_user ON alert_subscriptions(user_id, active);
              CREATE INDEX IF NOT EXISTS alert_subs_cell ON alert_subscriptions(cell_y, cell_x, active);
              CREATE TABLE IF NOT EXISTS whatsapp_otps(
                id TEXT PRIMARY KEY,
                phone TEXT NOT NULL,
                purpose TEXT NOT NULL,
                code_hash TEXT NOT NULL,
                expires_at REAL NOT NULL,
                attempts INTEGER NOT NULL DEFAULT 0,
                created_at REAL NOT NULL,
                consumed_at REAL,
                ip TEXT
              );
              CREATE INDEX IF NOT EXISTS whatsapp_otps_phone_purpose
                ON whatsapp_otps(phone, purpose, created_at);
            '''
            )
            cols = {r[1] for r in db.execute('PRAGMA table_info(users)')}
            if 'hash_iterations' not in cols:
                db.execute(
                    'ALTER TABLE users ADD COLUMN hash_iterations INTEGER NOT NULL DEFAULT 310000'
                )
            if 'is_admin' not in cols:
                db.execute(
                    'ALTER TABLE users ADD COLUMN is_admin INTEGER NOT NULL DEFAULT 0'
                )
            if 'created_at' not in cols:
                db.execute(
                    'ALTER TABLE users ADD COLUMN created_at REAL NOT NULL DEFAULT 0'
                )
                db.execute(
                    'UPDATE users SET created_at=? WHERE created_at=0 OR created_at IS NULL',
                    (time.time(),),
                )
            for col, decl in (
                ('first_name', 'TEXT NOT NULL DEFAULT \'\''),
                ('second_name', 'TEXT NOT NULL DEFAULT \'\''),
                ('family_name', 'TEXT NOT NULL DEFAULT \'\''),
                ('gender', 'TEXT NOT NULL DEFAULT \'\''),
                ('phone_verified', 'INTEGER NOT NULL DEFAULT 0'),
                ('country_code', 'TEXT NOT NULL DEFAULT \'SA\''),
            ):
                if col not in cols:
                    db.execute(f'ALTER TABLE users ADD COLUMN {col} {decl}')
            # Exact GPS for the owner's pin (public heatmap still uses cells only).
            meas_cols = {r[1] for r in db.execute('PRAGMA table_info(network_measurements)')}
            for col, decl in (
                ('gps_lat', 'REAL'),
                ('gps_lon', 'REAL'),
            ):
                if col not in meas_cols:
                    db.execute(
                        f'ALTER TABLE network_measurements ADD COLUMN {col} {decl}'
                    )
            # Allow multiple shared measurements per cell/hour (drop legacy unique).
            table_sql = db.execute(
                "SELECT sql FROM sqlite_master WHERE type='table' AND name='network_measurements'"
            ).fetchone()
            table_ddl = (
                (table_sql[0] or '').replace(' ', '').replace('\n', '') if table_sql else ''
            )
            needs_rebuild = 'UNIQUE(user_id,cell_y,cell_x,hour_bucket)' in table_ddl
            if needs_rebuild:
                db.execute('ALTER TABLE network_measurements RENAME TO network_measurements_old')
                db.execute(
                    '''CREATE TABLE network_measurements(
                        id TEXT PRIMARY KEY, user_id TEXT NOT NULL REFERENCES users(id) ON DELETE CASCADE,
                        download_mbps REAL NOT NULL, upload_mbps REAL NOT NULL, ping_ms REAL NOT NULL,
                        jitter_ms REAL, packet_loss_percent REAL, connection_type TEXT NOT NULL, connection_source TEXT NOT NULL,
                        carrier_name TEXT, carrier_source TEXT, cell_y INTEGER, cell_x INTEGER, location_accuracy_m REAL,
                        measurement_time REAL NOT NULL, created_at REAL NOT NULL, test_status TEXT NOT NULL,
                        server_id TEXT NOT NULL, session_id TEXT UNIQUE NOT NULL, hour_bucket INTEGER NOT NULL)'''
                )
                db.execute(
                    '''INSERT INTO network_measurements
                       SELECT id,user_id,download_mbps,upload_mbps,ping_ms,jitter_ms,packet_loss_percent,
                              connection_type,connection_source,carrier_name,carrier_source,cell_y,cell_x,
                              location_accuracy_m,measurement_time,created_at,test_status,server_id,session_id,hour_bucket
                       FROM network_measurements_old'''
                )
                db.execute('DROP TABLE network_measurements_old')
                db.execute(
                    'CREATE INDEX IF NOT EXISTS measurement_geo_time ON network_measurements(cell_y,cell_x,measurement_time)'
                )
                db.execute(
                    'CREATE INDEX IF NOT EXISTS measurement_time ON network_measurements(measurement_time)'
                )
        if os.name == 'posix':
            with suppress(OSError):
                os.chmod(path, 0o600)

    def seed_admin(self, phone='0530569197', password='123456', name='مدير النظام'):
        """Create admin once. Never wipe users/password on restart unless reset flag is set."""
        salt = secrets.token_hex(16)
        digest = hashlib.pbkdf2_hmac(
            'sha256', password.encode(), bytes.fromhex(salt), 600000
        ).hex()
        reset = os.getenv('SMARTCARE_ADMIN_RESET_PASSWORD') == '1'
        # Previous default admin phones — migrate/replace when the configured phone changes.
        superseded = ('0552515874',)
        with self.connect() as db:
            row = db.execute('SELECT id FROM users WHERE phone=?', (phone,)).fetchone()
            if not row:
                for old in superseded:
                    if old == phone:
                        continue
                    old_row = db.execute(
                        'SELECT id FROM users WHERE phone=?', (old,)
                    ).fetchone()
                    if old_row:
                        db.execute(
                            'UPDATE users SET phone=?, name=?, salt=?, password_hash=?, hash_iterations=600000, is_admin=1 WHERE phone=?',
                            (phone, name, salt, digest, old),
                        )
                        row = db.execute(
                            'SELECT id FROM users WHERE phone=?', (phone,)
                        ).fetchone()
                        break
            if row:
                if reset:
                    db.execute(
                        'UPDATE users SET name=?, salt=?, password_hash=?, hash_iterations=600000, is_admin=1 WHERE phone=?',
                        (name, salt, digest, phone),
                    )
                else:
                    db.execute(
                        'UPDATE users SET is_admin=1 WHERE phone=?',
                        (phone,),
                    )
            else:
                db.execute(
                    'INSERT INTO users(id,phone,name,salt,password_hash,hash_iterations,is_admin,created_at) VALUES(?,?,?,?,?,?,1,?)',
                    (
                        secrets.token_urlsafe(18),
                        phone,
                        name,
                        salt,
                        digest,
                        600000,
                        time.time(),
                    ),
                )
            for old in superseded:
                if old != phone:
                    db.execute('DELETE FROM users WHERE phone=?', (old,))
            # Seed OpenAI key when openai_api_key is empty (do not overwrite admin saves).
            openai_row = db.execute(
                "SELECT value FROM app_settings WHERE key='openai_api_key'"
            ).fetchone()
            default_key = default_openai_api_key()
            if default_key and (not openai_row or not (openai_row['value'] or '').strip()):
                db.execute(
                    'INSERT INTO app_settings(key,value,updated_at) VALUES(?,?,?) '
                    'ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at',
                    ('openai_api_key', default_key, time.time()),
                )

    def restore_runtime_secrets(self) -> list[str]:
        """Reload admin AI/WhatsApp settings from the durable vault after redeploy.

        The vault is the source of truth across GitHub/Render deploys. Fresh SQLite
        files are empty after redeploy, so we re-apply vault values every boot when
        present. Live admin saves update both DB and vault together.
        """
        vault = load_runtime_secrets(self.path)
        if not vault:
            return []
        restored: list[str] = []
        with self.connect() as db:
            for key in RUNTIME_SECRET_KEYS:
                if key not in vault:
                    continue
                value = vault.get(key)
                if not isinstance(value, str):
                    continue
                row = db.execute(
                    'SELECT value FROM app_settings WHERE key=?', (key,)
                ).fetchone()
                current = (row['value'] if row else None)
                if current == value:
                    continue
                db.execute(
                    'INSERT INTO app_settings(key,value,updated_at) VALUES(?,?,?) '
                    'ON CONFLICT(key) DO UPDATE SET value=excluded.value, updated_at=excluded.updated_at',
                    (key, value, time.time()),
                )
                restored.append(key)
        return restored

    def export_runtime_secrets(self) -> dict[str, str]:
        """Snapshot current secret settings for the durable vault."""
        out: dict[str, str] = {}
        with self.connect() as db:
            for key in RUNTIME_SECRET_KEYS:
                row = db.execute(
                    'SELECT value FROM app_settings WHERE key=?', (key,)
                ).fetchone()
                out[key] = ((row['value'] if row else '') or '')
        return out

    def persistence_ok(self) -> bool:
        """True when DB path looks like a mounted persistent volume."""
        path = Path(self.path).resolve()
        if os.name != 'posix':
            return True
        try:
            mounts = Path('/proc/mounts').read_text(encoding='utf-8', errors='ignore')
        except OSError:
            return path.as_posix().startswith('/var/data')
        # Any mount whose path is a prefix of the DB path counts as persistent.
        for line in mounts.splitlines():
            parts = line.split()
            if len(parts) < 2:
                continue
            mount = parts[1]
            if mount != '/' and path.as_posix().startswith(mount.rstrip('/') + '/'):
                if mount.rstrip('/') in {'/var/data', '/data'} or mount.startswith('/var/data'):
                    return True
        return path.as_posix().startswith('/var/data/') and any(
            line.split()[1].startswith('/var/data')
            for line in mounts.splitlines()
            if len(line.split()) >= 2
        )

    def user_count(self) -> int:
        with self.connect() as db:
            return int(db.execute('SELECT count(*) FROM users').fetchone()[0])

    @contextmanager
    def connect(self):
        db = sqlite3.connect(self.path, timeout=15)
        db.row_factory = sqlite3.Row
        db.execute('PRAGMA foreign_keys=ON')
        db.execute('PRAGMA journal_mode=WAL')
        db.execute('PRAGMA busy_timeout=15000')
        try:
            yield db
            db.commit()
        except Exception:
            db.rollback()
            raise
        finally:
            db.close()

    def cleanup(self):
        with self.connect() as db:
            cutoff = time.time() - QUALITY['retention_days'] * 86400
            db.execute(
                'DELETE FROM network_measurements WHERE measurement_time < ?',
                (cutoff,),
            )
            db.execute(
                'DELETE FROM service_complaints WHERE created_at < ?',
                (cutoff,),
            )
            db.execute(
                'DELETE FROM whatsapp_otps WHERE expires_at < ? OR (consumed_at IS NOT NULL AND consumed_at < ?)',
                (time.time(), time.time() - 86400),
            )
            db.execute('DELETE FROM auth_sessions WHERE expires < ?', (time.time(),))
