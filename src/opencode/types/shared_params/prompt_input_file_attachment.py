# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .prompt_mention import PromptMention
from .prompt_file_source import PromptFileSource

__all__ = ["PromptInputFileAttachment"]


class PromptInputFileAttachment(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    uri: Required[str]
    """
    A file: URL on the server (a file, a directory, or ?start=N&end=M for lines of a
    text file), a data: URL, or a media: ref from a message. Up to 20 MB.
    """

    description: str

    mention: PromptMention

    name: str

    source: PromptFileSource
