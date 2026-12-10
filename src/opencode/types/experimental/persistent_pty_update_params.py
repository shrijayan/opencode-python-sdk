# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import Required, Annotated, TypeAlias, TypedDict

from ..._utils import PropertyInfo

__all__ = ["PersistentPtyUpdateParams", "Size"]


class PersistentPtyUpdateParams(TypedDict, total=False):
    attachment_id: Annotated[str, PropertyInfo(alias="attachmentID")]

    size: Size

    title: Optional[str]


class SizeTyped(TypedDict, total=False):
    cols: Required[int]

    rows: Required[int]


Size: TypeAlias = Union[SizeTyped, Dict[str, object]]
