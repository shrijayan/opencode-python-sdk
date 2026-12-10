# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Union
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .._models import BaseModel

__all__ = ["DebugHeapDumpResponse", "DebugHeapDumpResponseMemory"]


class DebugHeapDumpResponseMemory(BaseModel):
    """
    The server process's memory in bytes, read just before the snapshot (Node's
    process.memoryUsage()). rss covers native memory the snapshot cannot show.
    """

    array_buffers: Union[Literal["Infinity", "-Infinity", "NaN"], float] = FieldInfo(alias="arrayBuffers")

    external: Union[Literal["Infinity", "-Infinity", "NaN"], float]

    heap_total: Union[Literal["Infinity", "-Infinity", "NaN"], float] = FieldInfo(alias="heapTotal")

    heap_used: Union[Literal["Infinity", "-Infinity", "NaN"], float] = FieldInfo(alias="heapUsed")

    rss: Union[Literal["Infinity", "-Infinity", "NaN"], float]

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


class DebugHeapDumpResponse(BaseModel):
    memory: DebugHeapDumpResponseMemory
    """
    The server process's memory in bytes, read just before the snapshot (Node's
    process.memoryUsage()). rss covers native memory the snapshot cannot show.
    """

    path: str

    pid: int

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
