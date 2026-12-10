# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import TypedDict

from ..shared_params.machine_update_mode import MachineUpdateMode

__all__ = ["MachineUpdateParams"]


class MachineUpdateParams(TypedDict, total=False):
    mode: MachineUpdateMode

    version: str
