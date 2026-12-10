# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from .._utils import PropertyInfo
from .shared_params.skill_id import SkillID

__all__ = ["SkillFileParams", "Location"]


class SkillFileParams(TypedDict, total=False):
    skill_id: Required[Annotated[SkillID, PropertyInfo(alias="skillID")]]

    location: Optional[Location]


class LocationTyped(TypedDict, total=False):
    directory: Optional[str]
    """Absolute path of the directory."""


Location: TypeAlias = Union[LocationTyped, Dict[str, object]]
