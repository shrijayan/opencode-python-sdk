# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

from .space_key import SpaceKey
from .space_name import SpaceName
from .space_value import SpaceValue

__all__ = ["SpaceChange"]


class SpaceChange(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    key: Required[SpaceKey]

    space: Required[SpaceName]
    """Client-chosen namespace: 1-128 letters, digits, '.', '_' or '-'."""

    value: Required[Optional[SpaceValue]]
