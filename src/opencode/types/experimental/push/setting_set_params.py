# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["SettingSetParams"]


class SettingSetParams(TypedDict, total=False):
    paused: Required[bool]

    until: int
    """Milliseconds since the Unix epoch"""
