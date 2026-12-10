# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID

__all__ = ["AppCallParams", "Location"]


class AppCallParams(TypedDict, total=False):
    name: Required[str]

    session_id: Required[Annotated[SessionID, PropertyInfo(alias="sessionID")]]

    arguments: Optional[Dict[str, object]]

    location: Optional[Location]


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
