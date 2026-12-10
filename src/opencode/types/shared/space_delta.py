# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .space_key import SpaceKey
from .space_name import SpaceName
from .space_entry import SpaceEntry
from .space_epoch import SpaceEpoch
from .space_cursor1 import SpaceCursor1
from .space_cursor2 import SpaceCursor2
from .space_revision import SpaceRevision

__all__ = ["SpaceDelta"]


class SpaceDelta(BaseModel):
    cursor: SpaceCursor2
    """Covers every change up to this page; save it to subscribe or sync from."""

    deleted: List[SpaceKey]

    entries: List[SpaceEntry]

    epoch: SpaceEpoch

    revision: SpaceRevision

    space: SpaceName
    """Client-chosen namespace: 1-128 letters, digits, '.', '_' or '-'."""

    type: Literal["delta"]

    next: Optional[SpaceCursor1] = None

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
