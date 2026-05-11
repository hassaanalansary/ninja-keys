import typing

from ninja.security import APIKeyHeader

from ninja_keys.models import AbstractAPIKey, get_api_key_model


class BaseApiKeyAuth(APIKeyHeader):
    param_name = "X-API-Key"
    model: typing.Optional[typing.Type[AbstractAPIKey]] = None

    def authenticate(self, request, key):
        if not key:
            return None
        return self.model.objects.is_valid(key)


class ApiKeyAuth(BaseApiKeyAuth):
    @property
    def model(self):  # type: ignore[override]
        return get_api_key_model()
