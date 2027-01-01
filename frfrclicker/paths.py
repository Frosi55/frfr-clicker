import json
import os
import sys
from pathlib import Path

from .engine import DEFAULTS, clean


def resource(*parts):
    base = Path(getattr(sys, "_MEIPASS", Path(__file__).resolve().parent.parent))
    return base.joinpath(*parts)


def data_dir():
    root = Path(os.environ.get("LOCALAPPDATA") or Path.home())
    path = root / "FrFr Clicker"
    path.mkdir(parents=True, exist_ok=True)
    return path


class Config:
    def __init__(self):
        self.file = data_dir() / "config.json"
        self.theme = "auto"
        self.lang = "en"
        self.settings = dict(DEFAULTS)
        try:
            saved = json.loads(self.file.read_text(encoding="utf-8"))
            if saved.get("theme") in {"auto", "light", "dark"}:
                self.theme = saved["theme"]
            if saved.get("lang") in {"en", "ar"}:
                self.lang = saved["lang"]
            self.settings = clean(saved.get("settings"))
        except (OSError, ValueError, AttributeError):
            pass

    def save(self):
        data = {"theme": self.theme, "lang": self.lang, "settings": self.settings}
        try:
            self.file.write_text(json.dumps(data), encoding="utf-8")
        except OSError:
            pass
