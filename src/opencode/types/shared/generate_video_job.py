# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .generate_video_error import GenerateVideoError
from .generate_video_running import GenerateVideoRunning
from .generate_video_completed import GenerateVideoCompleted

__all__ = ["GenerateVideoJob"]

GenerateVideoJob: TypeAlias = Union[GenerateVideoRunning, GenerateVideoCompleted, GenerateVideoError]
