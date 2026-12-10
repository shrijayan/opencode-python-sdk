# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ....._utils import PropertyInfo
from ....shared_params.push_level import PushLevel
from ....shared_params.push_device_id import PushDeviceID

__all__ = ["SessionSetParams"]


class SessionSetParams(TypedDict, total=False):
    device_id: Required[Annotated[PushDeviceID, PropertyInfo(alias="deviceID")]]
    """A lowercase canonical UUID chosen by the phone"""

    level: Required[PushLevel]

    until: int
    """Milliseconds since the Unix epoch"""
