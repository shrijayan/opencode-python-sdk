# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

__all__ = ["FileTicketParams"]


class FileTicketParams(TypedDict, total=False):
    path: Required[str]
    """
    A machine or workspace path, absolute or from its home: `gpu:/work/a.png`,
    `gpu:~/a.png`, `win:C:/Users/a.png`, `wrk_…:/workspace/a.png`.
    """
