# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["AutomationTriggerAt"]


class AutomationTriggerAt(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    at: Required[str]
    """
    An instant with an offset, a wall-clock time in tz such as "2026-10-27T09:00",
    or "in 10 minutes".
    """

    type: Required[Literal["at"]]

    tz: str
