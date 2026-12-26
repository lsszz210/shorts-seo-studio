#!/usr/bin/env python3
"""Entry point for the Shorts SEO Studio metadata linter.

Usage:
    python3 tools/shorts_seo_lint.py meta/example.json
    python3 tools/shorts_seo_lint.py meta/ --format markdown --out audit.md
    python3 tools/shorts_seo_lint.py meta/ --format json --strict

Exit codes: 0 READY, 1 NEEDS FIX, 2 error.
"""

from __future__ import annotations

import sys
from pathlib import Path

# Allow running this file directly from any working directory.
sys.path.insert(0, str(Path(__file__).resolve().parent))

from shortsseo.cli import main  # noqa: E402

if __name__ == "__main__":
    raise SystemExit(main())
