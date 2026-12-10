# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .config_identity_token import ConfigIdentityToken

__all__ = ["ConfigIdentityOidc"]


class ConfigIdentityOidc(BaseModel):
    client_id: str
    """Client ID registered with the identity provider."""

    issuer: str
    """OpenID Connect issuer URL.

    Its endpoints are discovered from /.well-known/openid-configuration.
    """

    name: str
    """Name of the sign-in, such as Acme SSO.

    Providers offer it as "Sign in with <name>" in /connect.
    """

    type: Literal["oidc"]

    callback_port: Optional[int] = None

    client_secret: Optional[str] = None

    redirect_uri: Optional[str] = None

    scope: Optional[str] = None

    token: Optional[ConfigIdentityToken] = None
    """
    Which token to send: "access" (default), the access token, or "id", the OpenID
    Connect ID token, for gateways that validate ID tokens.
    """

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
