# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from ..shared_params.model_ref import ModelRef
from ..shared_params.generate_file import GenerateFile
from ..shared_params.generate_image_file import GenerateImageFile
from ..shared_params.generate_video_aspect import GenerateVideoAspect
from ..shared_params.generate_video_resolution import GenerateVideoResolution

__all__ = ["VideoCreateParams"]


class VideoCreateParams(TypedDict, total=False):
    model: Required[ModelRef]

    prompt: Required[str]

    aspect: GenerateVideoAspect
    """Aspect ratio as width:height, or auto to follow the start image"""

    duration: int

    end: GenerateImageFile

    references: Iterable[GenerateFile]

    resolution: GenerateVideoResolution

    sound: bool

    start: GenerateImageFile
