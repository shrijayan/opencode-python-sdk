# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

__all__ = ["DebugHeapDumpParams"]


class DebugHeapDumpParams(TypedDict, total=False):
    directory: Optional[str]
    """Absolute server-local directory to write the snapshot into, created when
    missing.

    Defaults to the server's log directory.
    """
