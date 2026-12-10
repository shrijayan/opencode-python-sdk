# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import Literal, TypeAlias

from .generate_image_aspect import GenerateImageAspect

__all__ = ["GenerateVideoAspect"]

GenerateVideoAspect: TypeAlias = Union[Literal["auto"], GenerateImageAspect]
