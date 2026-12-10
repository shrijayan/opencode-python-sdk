# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, List, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .money_usd import MoneyUSD
from .usage_limits_budget_model import UsageLimitsBudgetModel
from .money_usd_per_million_tokens import MoneyUSDPerMillionTokens

__all__ = ["UsageLimitsBudget"]


class UsageLimitsBudget(BaseModel):
    id: str

    coverage: Literal["all", "models"]

    limit: MoneyUSD

    models: List[UsageLimitsBudgetModel]

    per: Literal["set", "model"]

    picked: bool

    resets_at: float = FieldInfo(alias="resetsAt")
    """Milliseconds since the Unix epoch"""

    scope: Literal["each", "combined"]

    shared: bool

    spent: MoneyUSD

    vendors: List[str]

    input_price_at_least: Optional[MoneyUSDPerMillionTokens] = FieldInfo(alias="inputPriceAtLeast", default=None)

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
