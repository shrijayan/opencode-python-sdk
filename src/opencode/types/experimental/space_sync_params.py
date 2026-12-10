# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable
from typing_extensions import Required, TypeAlias, TypedDict

from ..shared_params.space_name import SpaceName
from ..shared_params.space_cursor1 import SpaceCursor1

__all__ = ["SpaceSyncParams", "Space"]


class SpaceSyncParams(TypedDict, total=False):
    spaces: Required[Iterable[Space]]


class SpaceTyped(TypedDict, total=False):
    space: Required[SpaceName]
    """Client-chosen namespace: 1-128 letters, digits, '.', '_' or '-'."""

    cursor: SpaceCursor1


Space: TypeAlias = Union[SpaceTyped, Dict[str, object]]
