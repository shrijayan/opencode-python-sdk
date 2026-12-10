# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, Required, TypeAlias, TypedDict

__all__ = ["PromptFileSource", "PromptFileSourceVariant0", "PromptFileSourceVariant1"]


class PromptFileSourceVariant0(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    type: Required[Literal["inline"]]


class PromptFileSourceVariant1(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    type: Required[Literal["uri"]]

    uri: Required[str]


PromptFileSource: TypeAlias = Union[PromptFileSourceVariant0, PromptFileSourceVariant1]
