# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .prompt_mention import PromptMention
from .prompt_file_source import PromptFileSource

__all__ = ["PromptInputFileAttachment"]


class PromptInputFileAttachment(BaseModel):
    uri: str
    """
    A file: URL on the server (a file, a directory, or ?start=N&end=M for lines of a
    text file), a data: URL, or a media: ref from a message. Up to 20 MB.
    """

    description: Optional[str] = None

    mention: Optional[PromptMention] = None

    name: Optional[str] = None

    source: Optional[PromptFileSource] = None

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
