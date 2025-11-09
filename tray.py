import pystray, os, subprocess, sys
from PIL import Image, ImageDraw
from gui import GUI
from utils.scheduler import Scheduler

class TrayApp:
    def __init__(self):
        self.sch = Scheduler()
        self.icon = None

    def _icon(self):
        img = Image.new('RGB', (64, 64), color='white')
        d = ImageDraw.Draw(img)
        d.rectangle([10, 25, 18, 40], fill='black')
        d.rectangle([46, 25, 54, 40], fill='black')
        d.rectangle([18, 30, 46, 35], fill='black')
        return img

    def show_gui(self):
        try:
            dir_ = os.path.dirname(os.path.abspath(__file__))
            main = os.path.join(dir_, 'main.py')
            subprocess.Popen([sys.executable, main, '--no-tray'],
                           creationflags=subprocess.CREATE_NO_WINDOW if os.name == 'nt' else 0)
        except Exception as e:
            print(f"GUI launch failed: {e}")

    def test_remind(self): self.sch.manual()

    def quit(self):
        self.sch.stop()
        if self.icon: self.icon.stop()
        os._exit(0)

    def _menu(self):
        return pystray.Menu(
            pystray.MenuItem("Open Tracker", self.show_gui),
            pystray.MenuItem("Test Reminder", self.test_remind),
            pystray.Menu.SEPARATOR,
            pystray.MenuItem("Quit", self.quit)
        )

    def run(self):
        self.icon = pystray.Icon("exercise_tracker", self._icon(), "Exercise Tracker", menu=self._menu())
        self.sch.start()
        print("Exercise Tracker running in tray.")
        self.icon.run()
