import schedule, time, threading
from config import REMIND_HRS
from utils.notifications import NotifyMgr
from utils.data_manager import DataMgr

class Scheduler:
    def __init__(self):
        self.nm = NotifyMgr()
        self.dm = DataMgr()
        self.run = False
        self.thr = None

    def chk_remind(self):
        if not self.dm.day_done(): self.nm.remind()

    def start(self):
        if self.run: return
        self.run = True
        schedule.every(REMIND_HRS).hours.do(self.chk_remind)
        self.thr = threading.Thread(target=self._loop, daemon=True)
        self.thr.start()
        print(f"Scheduler started. Reminders every {REMIND_HRS} hours.")

    def stop(self):
        self.run = False
        schedule.clear()
        print("Scheduler stopped.")

    def _loop(self):
        while self.run:
            schedule.run_pending()
            time.sleep(60)

    def manual(self): self.chk_remind()
