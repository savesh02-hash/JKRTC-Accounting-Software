#!/usr/bin/env python3
"""
JKRTC Accounting Software - Main Entry Point
Comprehensive cashbook and ledger management system with integrated trial balance.

Author: Development Team
Version: 1.0.0
Last Modified: 2026-07-02
"""

import tkinter as tk
from pathlib import Path
import sys

# Import the main cashbook application
from cashbook_module import PerfectCashbook

def main():
    """Main application entry point."""
    root = tk.Tk()
    app = PerfectCashbook(root)
    root.mainloop()

if __name__ == "__main__":
    main()
