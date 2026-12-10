# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from ..shared.automation_info import AutomationInfo

__all__ = ["AutomationListResponse"]

AutomationListResponse: TypeAlias = List[AutomationInfo]
