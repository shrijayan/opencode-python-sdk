# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from ...shared_params.push_level import PushLevel

__all__ = ["SessionSetParams"]


class SessionSetParams(TypedDict, total=False):
    level: Required[PushLevel]

    until: int
    """Milliseconds since the Unix epoch"""
