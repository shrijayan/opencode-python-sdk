# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID
from ..shared_params.artifact_visibility import ArtifactVisibility

__all__ = ["ArtifactCreateParams", "Location"]


class ArtifactCreateParams(TypedDict, total=False):
    files: Required[Dict[str, str]]

    title: Required[str]

    entry: str

    location: Optional[Location]

    provider: str

    session_id: Annotated[SessionID, PropertyInfo(alias="sessionID")]

    visibility: ArtifactVisibility


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
