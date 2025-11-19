"""Launcher wrapper for TWAP example in project_root/src/advanced/twap.py

Usage: python twap.py BTCUSDT BUY 0.01 --slices 4 --dry-run
"""
import runpy
import sys
import os

BASE_ADV = os.path.join(os.path.dirname(__file__), "project_root", "src", "advanced")
BASE_SRC = os.path.join(os.path.dirname(__file__), "project_root", "src")
SCRIPT = os.path.join(BASE_ADV, "twap.py")
for p in (BASE_ADV, BASE_SRC):
    if p not in sys.path:
        sys.path.insert(0, p)

runpy.run_path(SCRIPT, run_name="__main__")
