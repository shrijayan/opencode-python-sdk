# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Union, Optional
from typing_extensions import Literal, TypeAlias

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["McpResourceContentPart", "McpResourceContentPartVariant0", "McpResourceContentPartVariant1"]


class McpResourceContentPartVariant0(BaseModel):
    text: str

    type: Literal["text"]

    uri: str

    api_meta: Optional[Dict[str, object]] = FieldInfo(alias="_meta", default=None)

    mime_type: Optional[str] = FieldInfo(alias="mimeType", default=None)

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


class McpResourceContentPartVariant1(BaseModel):
    blob: str

    type: Literal["blob"]

    uri: str

    api_meta: Optional[Dict[str, object]] = FieldInfo(alias="_meta", default=None)

    mime_type: Optional[str] = FieldInfo(alias="mimeType", default=None)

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


McpResourceContentPart: TypeAlias = Union[McpResourceContentPartVariant0, McpResourceContentPartVariant1]
