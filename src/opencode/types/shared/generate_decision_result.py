# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .money_usd import MoneyUSD
from .generate_usage import GenerateUsage
from .generate_native import GenerateNative
from .generate_decision_answer import GenerateDecisionAnswer

__all__ = ["GenerateDecisionResult"]


class GenerateDecisionResult(BaseModel):
    answers: List[GenerateDecisionAnswer]
    """One answer per question, in question order"""

    cost: Optional[MoneyUSD] = None

    native: Optional[GenerateNative] = None
    """Provider-specific data the shared fields do not cover"""

    tokens: Optional[GenerateUsage] = None
    """Token counts, when the provider reports them"""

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
