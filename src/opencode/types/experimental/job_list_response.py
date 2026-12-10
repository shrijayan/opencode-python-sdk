# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from ..shared.job_info import JobInfo

__all__ = ["JobListResponse"]

JobListResponse: TypeAlias = List[JobInfo]
