# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .session_context_usage_item_ref import SessionContextUsageItemRef
from .session_context_usage_raw_role import SessionContextUsageRawRole
from .session_context_usage_raw_slot import SessionContextUsageRawSlot
from .session_context_usage_bucket_id import SessionContextUsageBucketID

__all__ = ["SessionContextUsageRawPart"]


class SessionContextUsageRawPart(BaseModel):
    category: SessionContextUsageBucketID

    chars: int

    index: int

    offset_tokens: int = FieldInfo(alias="offsetTokens")

    role: SessionContextUsageRawRole

    slot: SessionContextUsageRawSlot

    title: str

    tokens: int

    wire: str

    meta: Optional[str] = None

    ref: Optional[SessionContextUsageItemRef] = None

    text: Optional[str] = None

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
