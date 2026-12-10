# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

from .prompt_base64 import PromptBase64

__all__ = ["GenerateDecisionFilePart"]


class GenerateDecisionFilePart(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    data: Required[PromptBase64]

    mime: Required[str]

    type: Required[Literal["file"]]

    name: str
