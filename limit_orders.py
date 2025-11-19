"""Launcher wrapper for limit_orders.py inside project_root/src

Usage: python limit_orders.py BTCUSDT SELL 0.002 56000 --dry-run
"""
import runpy
import sys
import os

BASE = os.path.join(os.path.dirname(__file__), "project_root", "src")
SCRIPT = os.path.join(BASE, "limit_orders.py")
if BASE not in sys.path:
    sys.path.insert(0, BASE)

runpy.run_path(SCRIPT, run_name="__main__")
