# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.job_kind import JobKind
from ..shared_params.job_status import JobStatus
from ..shared_params.session_id import SessionID

__all__ = ["JobListParams"]


class JobListParams(TypedDict, total=False):
    descendants: Optional[bool]
    """
    When sessionID is set, also include background jobs owned by child and nested
    subagent sessions.
    """

    kind: Optional[JobKind]
    """Filter by background job kind."""

    session_id: Annotated[Optional[SessionID], PropertyInfo(alias="sessionID")]
    """Filter to background jobs owned by this session."""

    status: Optional[JobStatus]
    """Filter by job status (running, completed, error, or cancelled)."""
