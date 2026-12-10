# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .generate_video_id import GenerateVideoID
from .generate_video_error_reason import GenerateVideoErrorReason

__all__ = ["GenerateVideoError"]


class GenerateVideoError(BaseModel):
    id: GenerateVideoID

    error: str

    reason: GenerateVideoErrorReason
    """failed: the provider failed the job.

    cancelled: the provider cancelled it. expired: the provider expired it. unknown:
    the provider gave no result in time
    """

    status: Literal["error"]

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
