# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .push_bell import PushBell
from .push_platform import PushPlatform
from .push_device_id import PushDeviceID
from .push_device_settings import PushDeviceSettings

__all__ = ["PushDevice", "Time"]


class Time(BaseModel):
    created: int
    """Milliseconds since the Unix epoch"""

    updated: int
    """Milliseconds since the Unix epoch"""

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


class PushDevice(BaseModel):
    id: PushDeviceID
    """A lowercase canonical UUID chosen by the phone"""

    expires_at: int = FieldInfo(alias="expiresAt")
    """Milliseconds since the Unix epoch"""

    name: str

    paused: bool

    platform: PushPlatform

    sessions: Dict[str, PushBell]

    settings: PushDeviceSettings

    time: Time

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
