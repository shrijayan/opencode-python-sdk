# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .automation_duration import AutomationDuration

__all__ = ["AutomationTriggerEvery"]


class AutomationTriggerEvery(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    every: Required[AutomationDuration]
    """A duration such as "90 seconds", "5 minutes" or "2 hours"."""

    type: Required[Literal["every"]]

    tz: str
