# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .generate_decision_file_part import GenerateDecisionFilePart
from .generate_decision_json_part import GenerateDecisionJsonPart
from .generate_decision_text_part import GenerateDecisionTextPart

__all__ = ["GenerateDecisionPart"]

GenerateDecisionPart: TypeAlias = Union[GenerateDecisionTextPart, GenerateDecisionJsonPart, GenerateDecisionFilePart]
