# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Literal, Required, TypedDict

from .generate_choice_value import GenerateChoiceValue

__all__ = ["GenerateChoiceQuestion", "Choice"]


class Choice(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    value: Required[GenerateChoiceValue]
    """Choice values are typed: true and "true" are different values"""

    description: str


class GenerateChoiceQuestion(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """Pick one value from a fixed set"""

    choices: Required[Iterable[Choice]]

    instructions: Required[str]

    name: Required[str]
    """Unique within the request; echoed on the matching answer"""

    type: Required[Literal["choice"]]
