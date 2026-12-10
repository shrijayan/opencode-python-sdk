# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .generate_error_answer import GenerateErrorAnswer
from .generate_score_answer import GenerateScoreAnswer
from .generate_choice_answer import GenerateChoiceAnswer
from .generate_predicate_answer import GeneratePredicateAnswer

__all__ = ["GenerateDecisionAnswer"]

GenerateDecisionAnswer: TypeAlias = Union[
    GeneratePredicateAnswer, GenerateChoiceAnswer, GenerateScoreAnswer, GenerateErrorAnswer
]
