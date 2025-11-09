import tkinter as tk
from tkinter import ttk, messagebox
from config import WIN_TITLE, WIN_SIZE, GOALS, is_run_day
from utils.data_manager import DataMgr
from utils.notifications import NotifyMgr

class GUI:
    def __init__(self):
        self.dm = DataMgr()
        self.nm = NotifyMgr()
        self.root = tk.Tk()
        self.root.title(WIN_TITLE)
        self.root.geometry(WIN_SIZE)
        self.root.resizable(False, False)
        self._ui()
        self._update()

    def _ui(self):
        ttk.Label(self.root, text="Daily Exercise Tracker", font=("Arial", 16, "bold")).pack(pady=10)
        pf = ttk.LabelFrame(self.root, text="Today's Progress", padding=10)
        pf.pack(fill="x", padx=20, pady=5)

        # Progress bars
        self._prog_bar(pf, "Push-ups", 50, "pu")
        self._prog_bar(pf, "Sit-ups", 30, "su")
        self._run_ui(pf)

        # Input frame
        inf = ttk.LabelFrame(self.root, text="Log Exercise", padding=10)
        inf.pack(fill="x", padx=20, pady=10)

        # Input fields
        self._input_field(inf, "Push-ups", "pu", self._add_pu)
        self._input_field(inf, "Sit-ups", "su", self._add_su)
        self._run_chk(inf)

        # Buttons
        bf = ttk.Frame(self.root)
        bf.pack(fill="x", padx=20, pady=10)
        ttk.Button(bf, text="Refresh", command=self._update).pack(side="left", padx=(0, 10))
        ttk.Button(bf, text="Test Reminder", command=self._test_rem).pack(side="left")
        self.status = ttk.Label(self.root, text="")
        self.status.pack(pady=10)

    def _prog_bar(self, parent, name, max_val, attr):
        f = ttk.Frame(parent)
        f.pack(fill="x", pady=5)
        ttk.Label(f, text=f"{name}:").pack(side="left")
        setattr(self, f"{attr}_lbl", ttk.Label(f, text=f"0 / {max_val}"))
        getattr(self, f"{attr}_lbl").pack(side="right")
        pb = ttk.Progressbar(parent, orient="horizontal", length=300, mode="determinate", maximum=max_val)
        setattr(self, f"{attr}_pb", pb)
        pb.pack(pady=2)

    def _run_ui(self, parent):
        f = ttk.Frame(parent)
        f.pack(fill="x", pady=5)
        ttk.Label(f, text="Running:").pack(side="left")
        self.run_lbl = ttk.Label(f, text="Not today")
        self.run_lbl.pack(side="right")

    def _input_field(self, parent, name, attr, cmd):
        f = ttk.Frame(parent)
        f.pack(fill="x", pady=5)
        ttk.Label(f, text=f"{name}:").pack(side="left")
        setattr(self, f"{attr}_var", tk.StringVar())
        e = ttk.Entry(f, textvariable=getattr(self, f"{attr}_var"), width=10)
        e.pack(side="left", padx=(10, 0))
        ttk.Button(f, text="Add", command=cmd).pack(side="right")

    def _run_chk(self, parent):
        f = ttk.Frame(parent)
        f.pack(fill="x", pady=5)
        ttk.Label(f, text="Running completed:").pack(side="left")
        self.run_var = tk.BooleanVar()
        self.run_chk = ttk.Checkbutton(f, variable=self.run_var, command=self._tog_run)
        self.run_chk.pack(side="left", padx=(10, 0))

    def _update(self):
        s = self.dm.summary()
        self.pu_lbl.config(text=f"{s['push_ups']['current']} / {s['push_ups']['goal']}")
        self.pu_pb.config(value=s['push_ups']['current'])
        self.su_lbl.config(text=f"{s['sit_ups']['current']} / {s['sit_ups']['goal']}")
        self.su_pb.config(value=s['sit_ups']['current'])

        if is_run_day():
            self.run_lbl.config(text="Completed" if s['running']['complete'] else "Not completed")
            self.run_var.set(s['running']['current'])
        else:
            self.run_lbl.config(text="Not today")
            self.run_chk.config(state="disabled")

        self.status.config(text="All exercises completed today!" if self.dm.day_done() else "Keep going! You can do it!",
                          foreground="green" if self.dm.day_done() else "orange")

    def _add_ex(self, typ, var_name):
        try:
            c = int(getattr(self, var_name).get())
            if c <= 0: raise ValueError
            cur = self.dm.today_data()[typ]
            tot = cur + c
            self.dm.update(typ, tot)
            getattr(self, var_name).set("")
            if tot >= GOALS[typ] > cur: self.nm.done(typ)
            if self.dm.day_done(): self.nm.day_done()
            self._update()
        except ValueError:
            messagebox.showerror("Error", "Please enter a valid positive number")

    def _add_pu(self): self._add_ex('push_ups', 'pu_var')
    def _add_su(self): self._add_ex('sit_ups', 'su_var')

    def _tog_run(self):
        done = self.run_var.get()
        self.dm.update('running', done)
        if done: self.nm.done('running')
        if self.dm.day_done(): self.nm.day_done()
        self._update()

    def _test_rem(self): self.nm.remind()

    def run(self): self.root.mainloop()
