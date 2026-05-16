#!/usr/bin/env python3
"""Emit macOS `open` commands for Figma html-to-design batch capture.

Usage:
  1. In Cursor, call generate_figma_design (existing file) once per screen and collect capture IDs
     in order matching tools/figma-screens.json.
  2. Save IDs one per line to tools/figma-capture-ids.txt (same count and order as figma-screens.json).
  3. Run: python3 tools/figma_emit_opens.py > /tmp/figma-opens.sh && bash /tmp/figma-opens.sh

Optional: FIGMA_DELAY_MS (default 2800), BASE_URL (default http://127.0.0.1:8767/portal.html)
"""
from __future__ import annotations

import json
import os
import urllib.parse
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCREENS = json.loads((ROOT / "tools" / "figma-screens.json").read_text())
IDS_PATH = ROOT / "tools" / "figma-capture-ids.txt"
BASE = os.environ.get("BASE_URL", "http://127.0.0.1:8767/portal.html").rstrip("?")
DELAY = int(os.environ.get("FIGMA_DELAY_MS", "2800"))


def main() -> None:
    raw = IDS_PATH.read_text().strip().splitlines()
    ids = [ln.strip() for ln in raw if ln.strip() and not ln.strip().startswith("#")]
    if len(ids) != len(SCREENS):
        raise SystemExit(f"Expected {len(SCREENS)} capture IDs in {IDS_PATH}, got {len(ids)}")
    for s, cap in zip(SCREENS, ids):
        q = s["query"] + "&figmaselector=" + urllib.parse.quote(s["selector"], safe="")
        base_url = f"{BASE}?{q}"
        enc = urllib.parse.quote(
            f"https://mcp.figma.com/mcp/capture/{cap}/submit", safe=""
        )
        frag = f"figmacapture={cap}&figmaendpoint={enc}&figmadelay={DELAY}"
        url = f"{base_url}#{frag}"
        print(f"open {json.dumps(url)}")
        print("sleep 6")


if __name__ == "__main__":
    main()
