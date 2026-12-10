# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Literal, Required, TypedDict

__all__ = ["GeneratePredicateQuestion", "Criteria"]


class Criteria(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    false: str

    true: str


class GeneratePredicateQuestion(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """The probability that a statement is true"""

    instructions: Required[str]

    name: Required[str]
    """Unique within the request; echoed on the matching answer"""

    type: Required[Literal["predicate"]]

    criteria: Criteria
