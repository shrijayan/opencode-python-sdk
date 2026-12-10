# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from .shared_params.model_ref import ModelRef
from .shared_params.generate_file import GenerateFile
from .shared_params.generate_image_aspect import GenerateImageAspect
from .shared_params.generate_image_resolution import GenerateImageResolution

__all__ = ["GenerateImageParams"]


class GenerateImageParams(TypedDict, total=False):
    model: Required[ModelRef]

    prompt: Required[str]

    aspect: GenerateImageAspect
    """Aspect ratio as width:height, for example 16:9"""

    images: Iterable[GenerateFile]

    n: int

    resolution: GenerateImageResolution
    """
    Size tier such as 1K, 2K or 4K; 1K is about as many pixels as 1024x1024 at the
    requested aspect
    """
