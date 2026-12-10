# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

__all__ = ["GenerateScoreQuestion", "Level"]


class Level(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    label: Required[str]

    description: str


class GenerateScoreQuestion(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Place the input on ordered levels, lowest first"""

    instructions: Required[str]

    levels: Required[Iterable[Level]]

    name: Required[str]
    """Unique within the request; echoed on the matching answer"""

    type: Required[Literal["score"]]
