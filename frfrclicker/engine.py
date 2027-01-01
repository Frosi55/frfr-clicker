import threading
import time

from . import keys, native

MIN_INTERVAL = 0.001
MAX_INTERVAL = 3600.0
UNITS = {"ms": 0.001, "s": 1.0, "min": 60.0}

DEFAULTS = {
    "mode": "rate",
    "rate": 10,
    "rate_unit": "s",
    "interval": 100,
    "interval_unit": "ms",
    "kind": "mouse",
    "button": "left",
    "double": False,
    "key": keys.DEFAULT_TARGET,
    "where": "cursor",
    "x": 0,
    "y": 0,
    "hotkey": keys.DEFAULT_HOTKEY,
    "hotkey_mode": "toggle",
    "limit": "off",
    "limit_clicks": 100,
    "limit_time": 30,
    "limit_time_unit": "s",
    "overlay": True,
    "corner": "tr",
}

CHOICES = {
    "mode": {"rate", "interval"},
    "rate_unit": {"s", "min"},
    "interval_unit": {"ms", "s", "min"},
    "kind": {"mouse", "keyboard"},
    "button": {"left", "middle", "right"},
    "where": {"cursor", "point"},
    "hotkey_mode": {"toggle", "hold"},
    "limit": {"off", "clicks", "time"},
    "limit_time_unit": {"s", "min"},
    "corner": {"tr", "tl", "br", "bl"},
}


def _number(value, low, high, fallback):
    try:
        value = float(value)
    except (TypeError, ValueError):
        return fallback
    if value != value:
        return fallback
    return min(max(value, low), high)


def clean(raw, base=None):
    out = dict(base or DEFAULTS)
    raw = raw if isinstance(raw, dict) else {}
    for key, options in CHOICES.items():
        if raw.get(key) in options:
            out[key] = raw[key]
    for key in ("double", "overlay"):
        if isinstance(raw.get(key), bool):
            out[key] = raw[key]
    if "rate" in raw:
        out["rate"] = _number(raw["rate"], 0.001, 1000, out["rate"])
    if "interval" in raw:
        out["interval"] = _number(raw["interval"], 0.001, 3600000, out["interval"])
    if "limit_clicks" in raw:
        out["limit_clicks"] = int(_number(raw["limit_clicks"], 1, 10_000_000, out["limit_clicks"]))
    if "limit_time" in raw:
        out["limit_time"] = _number(raw["limit_time"], 0.1, 100000, out["limit_time"])
    for key in ("x", "y"):
        if key in raw:
            out[key] = int(_number(raw[key], -100000, 100000, out[key]))
    if keys.valid(raw.get("hotkey"), True):
        out["hotkey"] = raw["hotkey"]
    if keys.valid(raw.get("key"), False):
        out["key"] = raw["key"]
    return out


def interval_of(s):
    if s["mode"] == "rate":
        per = 1.0 if s["rate_unit"] == "s" else 60.0
        value = per / s["rate"]
    else:
        value = s["interval"] * UNITS[s["interval_unit"]]
    return min(max(value, MIN_INTERVAL), MAX_INTERVAL)


def problem(s):
    if s["kind"] == "keyboard" and s["key"] == s["hotkey"]:
        return "same_key"
    if s["kind"] == "mouse" and s["where"] == "point" and s["x"] <= 8 and s["y"] <= 8:
        return "corner_point"
    return None


class Engine:
    def __init__(self, settings, on_change=None):
        self.settings = settings
        self._on_change = on_change or (lambda: None)
        self._lock = threading.Lock()
        self._stop = threading.Event()
        self._thread = None
        self.phase = "stopped"
        self.count = 0
        self.started = 0.0
        self.ended = 0.0
        self.reason = ""
        self.run_id = 0
        self.blocked = False

    def public(self):
        if self.phase == "running":
            elapsed = time.perf_counter() - self.started
        elif self.started and self.ended:
            elapsed = self.ended - self.started
        else:
            elapsed = 0.0
        blocked = self.blocked and self.phase == "running"
        return {"phase": self.phase, "count": self.count, "elapsed": round(elapsed, 2), "reason": self.reason, "run": self.run_id, "blocked": blocked}

    def running(self):
        return self.phase != "stopped"

    def start(self, delay=0.0):
        with self._lock:
            if self.phase != "stopped":
                return True
            s = dict(self.settings)
            issue = problem(s)
            if issue:
                self.reason = issue
                self._on_change()
                return False
            self._stop = threading.Event()
            self.phase = "starting" if delay else "running"
            self.count = 0
            self.reason = ""
            self.started = time.perf_counter()
            self.ended = 0.0
            self.blocked = False
            self.run_id += 1
            self._thread = threading.Thread(target=self._run, args=(s, delay, self._stop), daemon=True)
            self._thread.start()
        self._on_change()
        return True

    def stop(self, reason="user"):
        with self._lock:
            if self.phase == "stopped":
                return
            self.reason = reason
            self._stop.set()
            self.phase = "stopped"
            self.ended = time.perf_counter()
        self._on_change()

    def toggle(self, reason="hotkey"):
        if self.running():
            self.stop(reason)
        else:
            self.start()

    def _finish(self, stop, reason):
        with self._lock:
            if stop.is_set():
                return
            stop.set()
            self.reason = reason
            self.phase = "stopped"
            self.ended = time.perf_counter()
        self._on_change()

    def _act(self, s):
        if s["kind"] == "keyboard":
            if native.own_focus():
                return False
            native.press(int(s["key"][1:]))
            return True
        x, y = (s["x"], s["y"]) if s["where"] == "point" else native.cursor()
        if native.own_at(x, y):
            return False
        if s["where"] == "point":
            native.move(x, y)
        native.click(s["button"], 2 if s["double"] else 1)
        return True

    def _run(self, s, delay, stop):
        native.timer_resolution(True)
        try:
            if delay:
                if stop.wait(delay):
                    return
                with self._lock:
                    if stop.is_set():
                        return
                    self.phase = "running"
                    self.started = time.perf_counter()
                self._on_change()
            interval = interval_of(s)
            limit_clicks = s["limit_clicks"] if s["limit"] == "clicks" else 0
            limit_time = s["limit_time"] * (60 if s["limit_time_unit"] == "min" else 1) if s["limit"] == "time" else 0
            begin = time.perf_counter()
            due = begin
            while not stop.is_set():
                done = self._act(s)
                self.blocked = not done
                if done:
                    self.count += 1
                if limit_clicks and self.count >= limit_clicks:
                    self._finish(stop, "limit_clicks")
                    return
                due += interval
                now = time.perf_counter()
                if due < now - interval:
                    due = now
                wait = due - now
                if limit_time:
                    left = begin + limit_time - now
                    if left <= 0:
                        self._finish(stop, "limit_time")
                        return
                    if left < wait:
                        if not stop.wait(max(left, 0)):
                            self._finish(stop, "limit_time")
                        return
                if wait > 0 and stop.wait(wait):
                    return
        finally:
            native.timer_resolution(False)
