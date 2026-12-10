# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID

__all__ = ["AutomationListParams"]


class AutomationListParams(TypedDict, total=False):
    directory: Optional[str]
    """Only automations in the project that owns this directory."""

    session_id: Annotated[Optional[SessionID], PropertyInfo(alias="sessionID")]
    """Only automations created by this Session."""
