# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .session_id import SessionID
from .session_context_usage_step import SessionContextUsageStep
from .session_context_usage_cache import SessionContextUsageCache
from .session_context_usage_media import SessionContextUsageMedia
from .session_context_usage_bucket import SessionContextUsageBucket
from .session_context_usage_prompt import SessionContextUsagePrompt
from .session_context_usage_window import SessionContextUsageWindow

__all__ = ["SessionContextUsageInfo"]


class SessionContextUsageInfo(BaseModel):
    buckets: List[SessionContextUsageBucket]

    cache: SessionContextUsageCache

    compacted: bool

    compaction_count: int = FieldInfo(alias="compactionCount")

    estimated_total: int = FieldInfo(alias="estimatedTotal")

    media: SessionContextUsageMedia

    prompt: SessionContextUsagePrompt

    session_id: SessionID = FieldInfo(alias="sessionID")

    steps: List[SessionContextUsageStep]

    through_seq: int = FieldInfo(alias="throughSeq")

    window: SessionContextUsageWindow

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
