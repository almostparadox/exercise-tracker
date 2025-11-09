#!/usr/bin/env python3
import sys, os, argparse
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from tray import TrayApp
from gui import GUI

def main():
    p = argparse.ArgumentParser(description='Exercise Tracker')
    p.add_argument('--no-tray', action='store_true', help='GUI only')
    p.add_argument('--test-notification', action='store_true', help='Test notifications')
    a = p.parse_args()

    if a.test_notification:
        from utils.notifications import NotifyMgr
        NotifyMgr().remind()
        return

    (GUI if a.no_tray else TrayApp)().run()

if __name__ == "__main__":
    main()
