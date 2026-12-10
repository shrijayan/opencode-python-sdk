# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, TypeAlias, TypedDict

from .shared_params.vcs_mode import VcsMode
from .shared_params.vcs_untracked import VcsUntracked

__all__ = ["VcDiffParams", "Location"]


class VcDiffParams(TypedDict, total=False):
    mode: Required[VcsMode]

    base: Optional[str]

    context: Optional[int]

    location: Optional[Location]

    untracked: Optional[VcsUntracked]


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
