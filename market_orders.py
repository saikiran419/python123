"""Launcher wrapper — run the real script in project_root/src from workspace root.

Usage (from workspace root):
  python market_orders.py BTCUSDT BUY 0.001 --dry-run
"""
import runpy
import sys
import os

BASE = os.path.join(os.path.dirname(__file__), "project_root", "src")
SCRIPT = os.path.join(BASE, "market_orders.py")

# Ensure imports inside the target script find modules placed in project_root/src
if BASE not in sys.path:
    sys.path.insert(0, BASE)

runpy.run_path(SCRIPT, run_name="__main__")
