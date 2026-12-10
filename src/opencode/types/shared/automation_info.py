# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional

from pydantic import Field as FieldInfo

from ..._models import BaseModel
from .project_id import ProjectID
from .session_id import SessionID
from .automation_id import AutomationID
from .automation_action import AutomationAction
from .automation_status import AutomationStatus
from .automation_outcome import AutomationOutcome
from .automation_trigger1 import AutomationTrigger1

__all__ = ["AutomationInfo", "Time"]


class Time(BaseModel):
    created: float

    updated: float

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


class AutomationInfo(BaseModel):
    id: AutomationID

    action: AutomationAction

    directory: str

    name: str

    project_id: ProjectID = FieldInfo(alias="projectID")

    run_count: int = FieldInfo(alias="runCount")

    status: AutomationStatus

    time: Time

    trigger: AutomationTrigger1

    tz: str

    expires: Optional[float] = None

    last_outcome: Optional[AutomationOutcome] = FieldInfo(alias="lastOutcome", default=None)

    last_output: Optional[str] = FieldInfo(alias="lastOutput", default=None)

    last_run_at: Optional[float] = FieldInfo(alias="lastRunAt", default=None)

    next_due_at: Optional[float] = FieldInfo(alias="nextDueAt", default=None)

    running: Optional[bool] = None

    session_id: Optional[SessionID] = FieldInfo(alias="sessionID", default=None)

    state: Optional[object] = None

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
