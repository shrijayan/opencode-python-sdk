# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict
from typing_extensions import Literal, Required, TypedDict

__all__ = ["AutomationTriggerEvent"]


class AutomationTriggerEvent(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    event: Required[str]

    server: Required[str]

    type: Required[Literal["event"]]

    args: Dict[str, object]
