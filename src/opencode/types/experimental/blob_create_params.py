# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID

__all__ = ["BlobCreateParams"]


class BlobCreateParams(TypedDict, total=False):
    name: Optional[str]
    """A display name, such as the file name."""

    session_id: Annotated[Optional[SessionID], PropertyInfo(alias="sessionID")]
    """The session the blob belongs with.

    A label only: deleting the session keeps the blob.
    """
