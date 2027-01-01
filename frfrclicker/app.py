import webbrowser

import webview

from . import __version__, keys, native
from .engine import Engine, clean, interval_of, problem
from .paths import Config, resource
from .watch import Watcher

BACKGROUND = {"light": "#F4F3EF", "dark": "#141413"}
FULL = (1000, 700)
MINI = (900, 168)

LINKS = [
    {"id": "tiktok", "url": ""},
    {"id": "instagram", "url": "https://instagram.com/xgaaw", "handle": "@xgaaw"},
    {"id": "github", "url": "https://github.com/Frosi55", "handle": "Frosi55"},
]


class Api:
    def __init__(self, config):
        self._config = config
        self._window = None
        self._mini = False
        self._on_top = False
        self._notice = ""
        self._engine = Engine(config.settings, self._changed)
        self._watcher = Watcher(self._engine, lambda: self._config.settings)

    def _changed(self):
        self._watcher.refresh()

    def _apply(self, settings):
        self._config.settings = settings
        self._engine.settings = settings
        self._config.save()
        self._watcher.refresh()

    def _collect(self):
        w = self._watcher
        got = w.captured
        if got:
            w.captured = None
            code = got["code"]
            if code:
                s = dict(self._config.settings)
                other = "key" if got["target"] == "hotkey" else "hotkey"
                if s["kind"] == "keyboard" and code == s[other]:
                    self._notice = "same_key"
                else:
                    s[got["target"]] = code
                    self._notice = ""
                    self._apply(s)
        if w.picked:
            point = w.picked
            w.picked = None
            s = dict(self._config.settings, x=point["x"], y=point["y"], where="point")
            if problem(s) == "corner_point":
                self._notice = "corner_point"
            else:
                self._notice = ""
                self._apply(s)

    def state(self):
        self._collect()
        s = self._config.settings
        return {
            **self._engine.public(),
            "settings": s,
            "hotkey_name": keys.name(s["hotkey"]),
            "key_name": keys.name(s["key"]),
            "interval": interval_of(s),
            "capture": self._watcher.capture,
            "picking": self._watcher.picking,
            "notice": self._notice,
            "theme": self._config.theme,
            "lang": self._config.lang,
            "mini": self._mini,
            "on_top": self._on_top,
            "links": [{k: v for k, v in link.items() if k != "url"} for link in LINKS if link["url"]],
            "version": __version__,
        }

    def set_settings(self, raw):
        if self._engine.running():
            safe = {k: raw.get(k) for k in ("overlay", "corner") if isinstance(raw, dict) and k in raw}
            self._apply(clean(safe, self._config.settings))
            return self.state()
        self._notice = ""
        self._apply(clean(raw, self._config.settings))
        return self.state()

    def start(self):
        self._notice = ""
        self._watcher.cancel_capture()
        self._watcher.cancel_pick()
        self._engine.start(delay=1.0)
        if self._engine.reason in ("same_key", "corner_point") and not self._engine.running():
            self._notice = self._engine.reason
        return self.state()

    def stop(self):
        self._engine.stop("button")
        return self.state()

    def capture(self, target):
        if target in ("hotkey", "key") and not self._engine.running():
            self._notice = ""
            self._watcher.begin_capture(target)
        return self.state()

    def cancel_capture(self):
        self._watcher.cancel_capture()
        return self.state()

    def pick(self):
        if not self._engine.running():
            self._notice = ""
            self._watcher.begin_pick()
        return self.state()

    def cancel_pick(self):
        self._watcher.cancel_pick()
        return self.state()

    def dismiss(self):
        self._notice = ""

    def set_mini(self, on):
        self._mini = bool(on)
        if self._window:
            self._window.resize(*(MINI if self._mini else FULL))
        return self.state()

    def set_on_top(self, on):
        self._on_top = bool(on)
        hwnd = native.own_window("FrFr Clicker")
        if hwnd:
            native.topmost(hwnd, self._on_top)
        return self.state()

    def open_link(self, link_id):
        for link in LINKS:
            if link["id"] == link_id and link["url"]:
                webbrowser.open(link["url"])

    def set_theme(self, mode):
        if mode in {"auto", "light", "dark"}:
            self._config.theme = mode
            self._config.save()

    def set_lang(self, lang):
        if lang in {"en", "ar"}:
            self._config.lang = lang
            self._config.save()

    def shutdown(self):
        self._engine.stop("closed")
        self._watcher.close()


def main():
    native.dpi_aware()
    config = Config()
    api = Api(config)
    api._watcher.start()
    window = webview.create_window(
        "FrFr Clicker",
        str(resource("web", "index.html")),
        js_api=api,
        width=FULL[0],
        height=FULL[1],
        min_size=(760, 150),
        background_color=BACKGROUND["dark" if config.theme == "dark" else "light"],
    )
    api._window = window
    window.events.closing += api.shutdown
    webview.start(icon=str(resource("assets", "icon.ico")))
    api.shutdown()
