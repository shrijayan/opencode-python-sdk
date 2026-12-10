# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .model_ref import ModelRef
from .session_id import SessionID
from .session_context_usage_raw_part import SessionContextUsageRawPart
from .session_context_usage_prompt_source import SessionContextUsagePromptSource

__all__ = ["SessionContextUsageRawInfo"]


class SessionContextUsageRawInfo(BaseModel):
    measured_prompt: int = FieldInfo(alias="measuredPrompt")

    parts: List[SessionContextUsageRawPart]

    session_id: SessionID = FieldInfo(alias="sessionID")

    source: SessionContextUsagePromptSource

    through_seq: int = FieldInfo(alias="throughSeq")

    model: Optional[ModelRef] = None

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
