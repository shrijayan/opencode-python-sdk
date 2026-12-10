# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable, Optional
from typing_extensions import Required, TypedDict

from ..shared_params.machine_reach import MachineReach

__all__ = ["MachineAddParams"]


class MachineAddParams(TypedDict, total=False):
    name: Required[str]

    reach: Required[Iterable[MachineReach]]

    replace: Optional[bool]
