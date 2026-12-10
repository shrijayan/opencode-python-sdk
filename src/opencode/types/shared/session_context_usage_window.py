# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .model_ref import ModelRef

__all__ = ["SessionContextUsageWindow"]


class SessionContextUsageWindow(BaseModel):
    last_output: int = FieldInfo(alias="lastOutput")

    last_reasoning: int = FieldInfo(alias="lastReasoning")

    limit: int

    measured: int

    compaction_trigger: Optional[int] = FieldInfo(alias="compactionTrigger", default=None)

    model: Optional[ModelRef] = None

    reserve: Optional[int] = None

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
