# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ...._utils import PropertyInfo
from ...shared_params.push_platform import PushPlatform
from ...shared_params.push_device_settings import PushDeviceSettings

__all__ = ["DeviceRegisterParams"]


class DeviceRegisterParams(TypedDict, total=False):
    callback_url: Required[Annotated[str, PropertyInfo(alias="callbackURL")]]

    expires_at: Required[Annotated[int, PropertyInfo(alias="expiresAt")]]
    """Milliseconds since the Unix epoch"""

    name: Required[str]

    platform: Required[PushPlatform]

    public_key: Required[Annotated[str, PropertyInfo(alias="publicKey")]]

    settings: PushDeviceSettings
