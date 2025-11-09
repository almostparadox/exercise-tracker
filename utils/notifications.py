from plyer import notification
from config import get_msg

class NotifyMgr:
    def __init__(self): pass

    def remind(self):
        try:
            notification.notify(title="Exercise Reminder", message=get_msg(), app_name="Exercise Tracker", timeout=10)
        except:
            print("EXERCISE REMINDER:\n" + get_msg())

    def done(self, typ):
        msgs = {'push_ups': "Great job on your push-ups!", 'sit_ups': "Excellent work on your sit-ups!", 'running': "Awesome running session completed!"}
        try:
            notification.notify(title="Exercise Completed!", message=msgs.get(typ, "Exercise completed!"), app_name="Exercise Tracker", timeout=5)
        except:
            print(f"Exercise completed: {typ}")

    def day_done(self):
        try:
            notification.notify(title="Daily Goals Complete!", message="Congratulations! You've completed all exercises for today.", app_name="Exercise Tracker", timeout=8)
        except:
            print("DAILY GOALS COMPLETE! Congratulations!")
