import json, os
from datetime import date
from config import DATA_FILE, GOALS, is_run_day

class DataMgr:
    def __init__(self):
        self.df = DATA_FILE
        self._init_file()

    def _init_file(self):
        if not os.path.exists(self.df):
            os.makedirs(os.path.dirname(self.df), exist_ok=True)
            json.dump({}, open(self.df, 'w'), indent=2)

    def _load(self):
        try: return json.load(open(self.df, 'r'))
        except: return {}

    def _save(self, d):
        json.dump(d, open(self.df, 'w'), indent=2, default=str)

    def _key(self): return date.today().isoformat()

    def today_data(self):
        d = self._load()
        k = self._key()
        return d.get(k, {'push_ups': 0, 'sit_ups': 0, 'running': False, 'date': k})

    def update(self, typ, val):
        d = self._load()
        k = self._key()
        if k not in d: d[k] = {'push_ups': 0, 'sit_ups': 0, 'running': False, 'date': k}
        d[k][typ] = val
        self._save(d)

    def is_done(self, typ):
        td = self.today_data()
        return td.get('running', False) if typ == 'running' else td.get(typ, 0) >= GOALS.get(typ, 0)

    def day_done(self):
        ex = ['push_ups', 'sit_ups']
        if is_run_day(): ex.append('running')
        return all(self.is_done(e) for e in ex)

    def summary(self):
        td = self.today_data()
        return {
            'push_ups': {'current': td.get('push_ups', 0), 'goal': GOALS['push_ups'], 'complete': self.is_done('push_ups')},
            'sit_ups': {'current': td.get('sit_ups', 0), 'goal': GOALS['sit_ups'], 'complete': self.is_done('sit_ups')},
            'running': {'current': td.get('running', False), 'goal': is_run_day(), 'complete': self.is_done('running')}
        }
