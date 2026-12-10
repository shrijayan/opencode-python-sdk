# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID
from ..shared_params.automation_trigger import AutomationTrigger
from ..shared_params.automation_action_input import AutomationActionInput

__all__ = ["AutomationCreateParams"]


class AutomationCreateParams(TypedDict, total=False):
    action: Required[AutomationActionInput]
    """What it does: { type: "prompt", prompt, to?

    } sends a prompt; { type: "code", code, args? } runs Code Mode; { type: "shell",
    command } runs a fixed shell command.
    """

    name: Required[str]
    """A short label shown in lists."""

    trigger: Required[AutomationTrigger]
    """
    When it runs: { type: "at", at: "in 20 minutes" | "2026-10-27T09:00" }, { type:
    "every", every: "1 hour" } or { type: "cron", cron: "0 9 * * 1-5" }, each with
    an optional tz. Or { type: "event", server, event, args? } for a connected MCP
    server advertising push delivery.
    """

    directory: str
    """Where it runs when there is no Session.

    Defaults to the server user's home folder.
    """

    expires: str

    session_id: Annotated[SessionID, PropertyInfo(alias="sessionID")]
