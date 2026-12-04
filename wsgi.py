"""Render / gunicorn entrypoint.

Build Command:
  pip install -r requirements.txt

Start Command:
  gunicorn -b 0.0.0.0:$PORT -w 1 --threads 8 wsgi:app
"""
from __future__ import annotations

import sys
import types
from pathlib import Path

ROOT = Path(__file__).resolve().parent
PARENT = ROOT.parent

if str(PARENT) not in sys.path:
    sys.path.insert(0, str(PARENT))

# When this folder is the Render service root (not named "backend"),
# expose it as the `backend` package so `from backend.*` imports work.
if 'backend' not in sys.modules:
    if ROOT.name == 'backend':
        pass  # normal package layout: parent/backend/...
    else:
        pkg = types.ModuleType('backend')
        pkg.__path__ = [str(ROOT)]  # type: ignore[attr-defined]
        sys.modules['backend'] = pkg

from backend.flask_app import app  # noqa: E402

__all__ = ['app']
