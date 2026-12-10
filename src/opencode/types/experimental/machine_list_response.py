# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from ..shared.machine_info import MachineInfo

__all__ = ["MachineListResponse"]

MachineListResponse: TypeAlias = List[MachineInfo]
