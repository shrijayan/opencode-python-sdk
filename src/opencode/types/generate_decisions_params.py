# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .shared_params.model_ref import ModelRef
from .shared_params.generate_decision_part import GenerateDecisionPart
from .shared_params.generate_decision_question import GenerateDecisionQuestion

__all__ = ["GenerateDecisionsParams"]


class GenerateDecisionsParams(TypedDict, total=False):
    input: Required[Iterable[GenerateDecisionPart]]
    """The evidence every question is asked about, in order"""

    model: Required[ModelRef]

    questions: Required[Iterable[GenerateDecisionQuestion]]
    """Question names must be unique; duplicates fail with InvalidRequestError"""
