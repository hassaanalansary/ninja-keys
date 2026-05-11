import pytest
from django.test import override_settings

from ninja_keys.conf import DEFAULTS, ninja_keys_settings
from ninja_keys.models import APIKey, get_api_key_model


def test_default_api_key_model() -> None:
    assert ninja_keys_settings.API_KEY_MODEL == "ninja_keys.APIKey"


def test_invalid_setting_raises_attribute_error() -> None:
    with pytest.raises(AttributeError, match="Invalid NINJA_KEYS setting"):
        _ = ninja_keys_settings.NONEXISTENT_SETTING


def test_defaults_cover_all_expected_keys() -> None:
    assert "API_KEY_MODEL" in DEFAULTS


def test_get_api_key_model_returns_default() -> None:
    model = get_api_key_model()
    assert model is APIKey


@override_settings(NINJA_KEYS={"API_KEY_MODEL": "ninja_keys.APIKey"})
def test_override_api_key_model() -> None:
    ninja_keys_settings.reload()
    assert ninja_keys_settings.API_KEY_MODEL == "ninja_keys.APIKey"
    ninja_keys_settings.reload()


@override_settings(NINJA_KEYS={})
def test_empty_ninja_keys_uses_defaults() -> None:
    ninja_keys_settings.reload()
    assert ninja_keys_settings.API_KEY_MODEL == DEFAULTS["API_KEY_MODEL"]
    ninja_keys_settings.reload()


def test_setting_changed_signal_reloads_cache() -> None:
    from django.test.signals import setting_changed

    ninja_keys_settings._cached = {"API_KEY_MODEL": "ninja_keys.APIKey"}
    setting_changed.send(sender=None, setting="NINJA_KEYS", value={}, enter=True)
    assert ninja_keys_settings._cached == {}


def test_unrelated_setting_changed_does_not_reload_cache() -> None:
    from django.test.signals import setting_changed

    ninja_keys_settings._cached = {"API_KEY_MODEL": "ninja_keys.APIKey"}
    setting_changed.send(sender=None, setting="OTHER_SETTING", value={}, enter=True)
    assert ninja_keys_settings._cached == {"API_KEY_MODEL": "ninja_keys.APIKey"}
    ninja_keys_settings.reload()


def test_api_key_model_is_swappable() -> None:
    assert APIKey._meta.swappable == "NINJA_KEYS_API_KEY_MODEL"


def test_api_key_model_is_not_abstract() -> None:
    assert APIKey._meta.abstract is False
