# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, TypeAlias, TypedDict

from ..shared_params.space_name import SpaceName
from ..shared_params.space_cursor1 import SpaceCursor1

__all__ = ["SpaceSubscribeParams", "Space"]


class SpaceSubscribeParams(TypedDict, total=False):
    spaces: Required[Iterable[Space]]

    stream: Required[str]
    """The stream ID from the stream's server.connected event."""


class SpaceTyped(TypedDict, total=False):
    cursor: Required[SpaceCursor1]

    space: Required[SpaceName]
    """Client-chosen namespace: 1-128 letters, digits, '.', '_' or '-'."""


Space: TypeAlias = Union[SpaceTyped, Dict[str, object]]
