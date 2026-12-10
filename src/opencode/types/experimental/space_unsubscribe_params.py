# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from ..shared_params.space_name import SpaceName

__all__ = ["SpaceUnsubscribeParams"]


class SpaceUnsubscribeParams(TypedDict, total=False):
    spaces: Required[Iterable[SpaceName]]

    stream: Required[str]
    """The stream ID from the stream's server.connected event."""
