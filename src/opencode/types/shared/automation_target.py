# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Union, Optional
from typing_extensions import TypeAlias

from pydantic import Field as FieldInfo

from .agent_id import AgentID
from ..._models import BaseModel
from .session_id import SessionID

__all__ = ["AutomationTarget", "AutomationTargetVariant0", "AutomationTargetVariant1"]


class AutomationTargetVariant0(BaseModel):
    session: SessionID

    model: Optional[object] = None

    subagent: Optional[object] = None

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


class AutomationTargetVariant1(BaseModel):
    subagent: AgentID

    model: Optional[str] = None
    """
    A model written "providerID/modelID", or "providerID/modelID#variant" to include
    a variant.
    """

    session: Optional[object] = None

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


AutomationTarget: TypeAlias = Union[AutomationTargetVariant0, AutomationTargetVariant1]
