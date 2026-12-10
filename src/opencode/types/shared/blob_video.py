# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .blob_id import BlobID
from ..._models import BaseModel
from .blob_size import BlobSize
from .session_id import SessionID
from .blob_metadata import BlobMetadata

__all__ = ["BlobVideo", "Time"]


class Time(BaseModel):
    created: float

    updated: float

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]


class BlobVideo(BaseModel):
    id: BlobID
    """A stored blob, such as a generated video or an uploaded image"""

    bytes: float

    mime: str

    time: Time

    type: Literal["video"]

    duration_ms: Optional[float] = FieldInfo(alias="durationMs", default=None)
    """Length in milliseconds, read from the bytes when stored.

    Missing when the headers don't say.
    """

    metadata: Optional[BlobMetadata] = None

    name: Optional[str] = None

    session_id: Optional[SessionID] = FieldInfo(alias="sessionID", default=None)
    """The session the blob was made in.

    A label only: deleting the session keeps the blob.
    """

    size: Optional[BlobSize] = None
    """Missing when the headers don't say."""

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
