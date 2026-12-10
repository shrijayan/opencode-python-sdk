# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .job_image import JobImage
from .job_shell import JobShell
from .job_video import JobVideo
from .job_subagent import JobSubagent
from .job_code_mode import JobCodeMode

__all__ = ["JobInfo"]

JobInfo: TypeAlias = Union[JobShell, JobSubagent, JobImage, JobVideo, JobCodeMode]
