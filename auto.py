import os
from win32com.client import Dispatch

def create_shortcut():
    try:
        d = os.path.dirname(os.path.abspath(__file__))
        main = os.path.join(d, 'main.py')
        startup = os.path.join(os.environ['APPDATA'], 'Microsoft', 'Windows', 'Start Menu', 'Programs', 'Startup')
        lnk = os.path.join(startup, 'Exercise Tracker.lnk')
        py = r'C:\Users\Saddam\AppData\Local\Programs\Python\Python310\pythonw.exe'

        shell = Dispatch('WScript.Shell')
        s = shell.CreateShortCut(lnk)
        s.Targetpath = py
        s.Arguments = f'"{main}"'
        s.WorkingDirectory = d
        s.IconLocation = py
        s.save()

        print("SUCCESS! Shortcut created.")
        print(f"Location: {lnk}")
        return True
    except Exception as e:
        print(f"ERROR: {e}")
        return False

if __name__ == "__main__":
    create_shortcut()
    input("Press Enter...")
