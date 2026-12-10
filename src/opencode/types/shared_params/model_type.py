# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypeAlias

__all__ = ["ModelType"]

ModelType: TypeAlias = Union[
    Literal["chat", "decision", "image", "video", "realtime", "embedding", "transcription"], str
]
