# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Iterable, Optional
from typing_extensions import TypeAlias, TypedDict

from .shared_params.model_type import ModelType

__all__ = ["ModelListParams", "Location"]


class ModelListParams(TypedDict, total=False):
    location: Optional[Location]

    types: Optional[Iterable[ModelType]]
    """Only list models of these types.

    Defaults to chat, the only type offered for sessions.
    """


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
