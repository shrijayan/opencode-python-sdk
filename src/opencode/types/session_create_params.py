# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from .._utils import PropertyInfo
from .shared_params.agent_id import AgentID
from .shared_params.model_ref import ModelRef
from .shared_params.session_id import SessionID
from .shared_params.session_metadata import SessionMetadata
from .shared_params.permission_ruleset import PermissionRuleset
from .shared_params.location_public_ref import LocationPublicRef

__all__ = ["SessionCreateParams"]


class SessionCreateParams(TypedDict, total=False):
    id: Optional[SessionID]
    """
    If a session with this ID already exists, it is returned unchanged, so retries
    are safe.
    """

    agent: Optional[AgentID]

    location: Optional[LocationPublicRef]
    """Defaults to the server's working directory. Ignored when parentID is set."""

    metadata: Optional[SessionMetadata]
    """Opaque to OpenCode.

    Child sessions inherit the parent's metadata unless you pass your own.
    """

    model: Optional[ModelRef]

    parent_id: Annotated[Optional[SessionID], PropertyInfo(alias="parentID")]
    """Creates a child session at the parent's location.

    Each time the child finishes running, it sends its last reply to the parent as a
    `<background-result kind="subagent">` message and wakes the parent, unless the
    parent has a staged revert.
    """

    permissions: Optional[PermissionRuleset]
    """Applied on top of the agent's rules.

    Child sessions inherit the parent's rules unless you pass your own.
    """

    title: Optional[str]
