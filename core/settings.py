"""Persistent application settings for NetLens.

Settings live in %APPDATA%\\NetLens\\settings.json on Windows (with a
~/.config fallback for development).  Everything that the user can tweak in
the Settings dialog is stored here so it survives restarts.
"""
from __future__ import annotations

import json
import os
from pathlib import Path
from typing import Any, Callable

APP_NAME = "NetLens"


def _settings_dir() -> Path:
    appdata = os.environ.get("APPDATA")
    if appdata:
        return Path(appdata) / APP_NAME
    return Path.home() / ".config" / APP_NAME


def _detect_language() -> str:
    """Follow the Windows display language on first run."""
    try:
        import ctypes

        lang_id = ctypes.windll.kernel32.GetUserDefaultUILanguage()
        if (lang_id & 0xFF) == 0x19:  # Russian (any region)
            return "ru"
    except Exception:
        pass
    return "en"


DEFAULT_LANGUAGE = _detect_language()

DEFAULTS: dict[str, Any] = {
    "theme": "dark",                  # dark | light | system
    "language": DEFAULT_LANGUAGE,     # en | ru
    "font_size": 13,
    "density": "comfortable",         # comfortable | compact
    "interface": "",                  # remembered adapter name
    "subnet": "",                     # remembered subnet / target
    "export_dir": "",
    "auto_scan": False,
    "notifications": True,
    "live_interval": 60,
    "scan_timeout": 2.0,
    "first_run_done": False,
    "geometry": "",                   # base64-encoded window geometry
}

_THEME_VALUES = {"dark", "light", "system"}
_LANG_VALUES = {"en", "ru"}
_DENSITY_VALUES = {"comfortable", "compact"}


class Settings:
    """Small JSON-backed settings store with change listeners."""

    def __init__(self, path: Path | str | None = None):
        self.path = Path(path) if path else (_settings_dir() / "settings.json")
        self._data: dict[str, Any] = dict(DEFAULTS)
        self._listeners: list[Callable[[str, Any], None]] = []
        self.load()

    # ------------------------------------------------------------------ IO
    def load(self) -> None:
        try:
            raw = json.loads(self.path.read_text(encoding="utf-8"))
        except (OSError, ValueError, TypeError):
            return
        if not isinstance(raw, dict):
            return
        for key, value in raw.items():
            if key in self._data:
                self._data[key] = value
        self._validate()

    def save(self) -> None:
        try:
            self.path.parent.mkdir(parents=True, exist_ok=True)
            self.path.write_text(
                json.dumps(self._data, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
        except OSError:
            pass

    def _validate(self) -> None:
        if self._data.get("theme") not in _THEME_VALUES:
            self._data["theme"] = "dark"
        if self._data.get("language") not in _LANG_VALUES:
            self._data["language"] = DEFAULT_LANGUAGE
        if self._data.get("density") not in _DENSITY_VALUES:
            self._data["density"] = "comfortable"
        try:
            self._data["font_size"] = max(10, min(20, int(self._data["font_size"])))
        except (TypeError, ValueError, KeyError):
            self._data["font_size"] = 13
        try:
            self._data["live_interval"] = int(self._data.get("live_interval", 60))
        except (TypeError, ValueError):
            self._data["live_interval"] = 60
        try:
            self._data["scan_timeout"] = float(self._data.get("scan_timeout", 2.0))
        except (TypeError, ValueError):
            self._data["scan_timeout"] = 2.0

    # --------------------------------------------------------------- access
    def get(self, key: str, default: Any = None) -> Any:
        return self._data.get(key, default)

    def all(self) -> dict[str, Any]:
        return dict(self._data)

    def set(self, key: str, value: Any, *, save: bool = True, notify: bool = True) -> None:
        if self._data.get(key) == value:
            return
        self._data[key] = value
        self._validate()
        if save:
            self.save()
        if notify:
            self._notify(key, value)

    def update(self, values: dict[str, Any], *, save: bool = True, notify: bool = True) -> None:
        changed = False
        for key, value in values.items():
            if key in self._data and self._data[key] != value:
                self._data[key] = value
                changed = True
        if not changed:
            return
        self._validate()
        if save:
            self.save()
        if notify:
            self._notify("multiple", values)

    # ------------------------------------------------------------ listeners
    def changed(self, callback: Callable[[str, Any], None]) -> Callable[[str, Any], None]:
        if callback not in self._listeners:
            self._listeners.append(callback)
        return callback

    def remove_listener(self, callback: Callable[[str, Any], None]) -> None:
        if callback in self._listeners:
            self._listeners.remove(callback)

    def _notify(self, key: str, value: Any) -> None:
        for callback in list(self._listeners):
            try:
                callback(key, value)
            except Exception:
                # A broken listener must never break the application.
                pass

    def reset(self) -> None:
        self._data = dict(DEFAULTS)
        self.save()
        self._notify("multiple", self._data)


settings = Settings()
