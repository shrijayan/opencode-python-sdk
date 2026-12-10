# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.session_id import SessionID
from ..shared_params.artifact_provider_id import ArtifactProviderID

__all__ = ["ArtifactListParams", "Location"]


class ArtifactListParams(TypedDict, total=False):
    location: Optional[Location]

    provider: Optional[ArtifactProviderID]

    session_id: Annotated[Optional[SessionID], PropertyInfo(alias="sessionID")]


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
