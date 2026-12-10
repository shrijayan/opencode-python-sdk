# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from ...shared.machine_file_entry import MachineFileEntry

__all__ = ["FileListResponse"]

FileListResponse: TypeAlias = List[MachineFileEntry]
