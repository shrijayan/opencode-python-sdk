# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .generate_score_question import GenerateScoreQuestion
from .generate_choice_question import GenerateChoiceQuestion
from .generate_predicate_question import GeneratePredicateQuestion

__all__ = ["GenerateDecisionQuestion"]

GenerateDecisionQuestion: TypeAlias = Union[GeneratePredicateQuestion, GenerateChoiceQuestion, GenerateScoreQuestion]
