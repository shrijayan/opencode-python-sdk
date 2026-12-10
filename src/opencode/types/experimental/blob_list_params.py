# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID
from ..shared_params.blob_list_cursor import BlobListCursor

__all__ = ["BlobListParams"]


class BlobListParams(TypedDict, total=False):
    cursor: Optional[BlobListCursor]
    """Opaque cursor from a previous page's cursor.next or cursor.previous.

    It carries that page's filter, so sessionID and mime are ignored.
    """

    limit: Optional[int]
    """Maximum number of blobs to return. Defaults to 50."""

    mime: Optional[str]
    """
    Only blobs whose mime type starts with this, matched case-sensitively: video/
    for every video, image/png for PNGs.
    """

    session_id: Annotated[Optional[SessionID], PropertyInfo(alias="sessionID")]
    """Only blobs made in this session."""
