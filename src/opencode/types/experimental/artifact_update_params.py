# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID

__all__ = ["ArtifactUpdateParams", "Location"]


class ArtifactUpdateParams(TypedDict, total=False):
    files: Required[Dict[str, str]]

    entry: str

    location: Optional[Location]

    session_id: Annotated[SessionID, PropertyInfo(alias="sessionID")]

    title: str


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
