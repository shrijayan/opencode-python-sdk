# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["AutomationShellActionInput"]


class AutomationShellActionInput(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    command: Required[str]
    """The fixed shell command to run on each trigger without a model."""

    type: Required[Literal["shell"]]
