"""
Launcher script for CoC Wall Crafter.
Usage: python main.py
"""

import sys
from app import run_server

if __name__ == "__main__":
    auto_open = "--no-browser" not in sys.argv
    run_server(port=5000, auto_open=auto_open)
