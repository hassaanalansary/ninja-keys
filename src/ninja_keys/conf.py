from django.conf import settings
from django.test.signals import setting_changed

DEFAULTS = {
    "API_KEY_MODEL": "ninja_keys.APIKey",
}


class NinjaKeysSettings:
    def __init__(self) -> None:
        self._cached: dict = {}

    def _load(self) -> dict:
        user_settings = getattr(settings, "NINJA_KEYS", {})
        return {**DEFAULTS, **user_settings}

    def __getattr__(self, name: str):
        if name not in DEFAULTS:
            raise AttributeError(f"Invalid NINJA_KEYS setting: '{name}'")
        if name not in self._cached:
            self._cached = self._load()
        return self._cached[name]

    def reload(self) -> None:
        self._cached = {}


ninja_keys_settings = NinjaKeysSettings()


def _reload_on_change(*, setting: str, **kwargs) -> None:
    if setting == "NINJA_KEYS":
        ninja_keys_settings.reload()


setting_changed.connect(_reload_on_change)
