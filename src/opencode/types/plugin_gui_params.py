# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, TypeAlias, TypedDict

from .shared_params.plugin_id import PluginID

__all__ = ["PluginGuiParams", "Location"]


class PluginGuiParams(TypedDict, total=False):
    id: Required[PluginID]

    location: Optional[Location]


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
