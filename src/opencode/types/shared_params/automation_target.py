# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Required, TypeAlias, TypedDict

from .agent_id import AgentID
from .session_id import SessionID

__all__ = ["AutomationTarget", "AutomationTargetVariant0", "AutomationTargetVariant1"]


class AutomationTargetVariant0(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    session: Required[SessionID]

    model: object

    subagent: object


class AutomationTargetVariant1(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    subagent: Required[AgentID]

    model: str
    """
    A model written "providerID/modelID", or "providerID/modelID#variant" to include
    a variant.
    """

    session: object


AutomationTarget: TypeAlias = Union[AutomationTargetVariant0, AutomationTargetVariant1]
