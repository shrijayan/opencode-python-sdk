# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo

__all__ = ["SessionContextUsageParams"]


class SessionContextUsageParams(TypedDict, total=False):
    include_text: Annotated[Optional[bool], PropertyInfo(alias="includeText")]

    top_items: Annotated[Optional[int], PropertyInfo(alias="topItems")]
