# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from .job_time import JobTime
from ..._models import BaseModel
from .job_status import JobStatus
from .session_id import SessionID

__all__ = ["JobSubagent"]


class JobSubagent(BaseModel):
    id: str

    agent: str

    child_session_id: SessionID = FieldInfo(alias="childSessionID")

    description: str

    kind: Literal["subagent"]

    session_id: SessionID = FieldInfo(alias="sessionID")

    status: JobStatus

    time: JobTime

    title: Optional[str] = None

    if TYPE_CHECKING:
        # Some versions of Pydantic <2.8.0 have a bug and don’t allow assigning a
        # value to this field, so for compatibility we avoid doing it at runtime.
        __pydantic_extra__: Dict[str, object] = FieldInfo(init=False)  # pyright: ignore[reportIncompatibleVariableOverride]

        # Stub to indicate that arbitrary properties are accepted.
        # To access properties that are not valid identifiers you can use `getattr`, e.g.
        # `getattr(obj, '$type')`
        def __getattr__(self, attr: str) -> object: ...
    else:
        __pydantic_extra__: Dict[str, object]
