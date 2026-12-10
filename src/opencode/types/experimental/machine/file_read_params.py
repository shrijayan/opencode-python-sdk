# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, TypedDict

__all__ = ["FileReadParams"]


class FileReadParams(TypedDict, total=False):
    path: Required[str]
    """
    A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
    `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.
    """

    ticket: Optional[str]
