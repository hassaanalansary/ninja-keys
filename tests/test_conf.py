from django.test import override_settings

from ninja_keys.models import APIKey, get_api_key_model


def test_get_api_key_model_returns_default() -> None:
    assert get_api_key_model() is APIKey


@override_settings(NINJA_KEYS_API_KEY_MODEL="ninja_keys.APIKey")
def test_get_api_key_model_with_explicit_setting() -> None:
    assert get_api_key_model() is APIKey


def test_api_key_model_is_swappable() -> None:
    assert APIKey._meta.swappable == "NINJA_KEYS_API_KEY_MODEL"


def test_api_key_model_is_not_abstract() -> None:
    assert APIKey._meta.abstract is False
