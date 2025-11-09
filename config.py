from datetime import datetime

GOALS = {'push_ups': 50, 'sit_ups': 30, 'running': False}
RUN_DAYS = [0, 3, 5]  # Mon, Thu, Sat
REMIND_HRS = 3
MSG = "Time for exercise! Don't forget your daily goals:\n- {push_ups} push-ups\n- {sit_ups} sit-ups{running_msg}"
DATA_FILE = "data/exercise_data.json"
WIN_TITLE = "Exercise Tracker"
WIN_SIZE = "400x500"

def is_run_day(): return datetime.now().weekday() in RUN_DAYS
def get_run_msg(): return "\n- Running session" if is_run_day() else ""
def get_msg(): return MSG.format(push_ups=GOALS['push_ups'], sit_ups=GOALS['sit_ups'], running_msg=get_run_msg())
