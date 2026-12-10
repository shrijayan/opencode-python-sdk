# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .automation_target import AutomationTarget

__all__ = ["AutomationPromptActionInput"]


class AutomationPromptActionInput(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    prompt: Required[str]
    """
    The message the target Session receives, with enough context to act on it
    without this conversation.
    """

    type: Required[Literal["prompt"]]

    to: AutomationTarget
