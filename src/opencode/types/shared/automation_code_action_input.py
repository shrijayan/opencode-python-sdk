# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import TYPE_CHECKING, Dict, Optional
from typing_extensions import Literal

from pydantic import Field as FieldInfo

from ..._models import BaseModel

__all__ = ["AutomationCodeActionInput"]


class AutomationCodeActionInput(BaseModel):
    code: str
    """Code Mode JavaScript run on each trigger with no model (32 KB output cap).

    Call tools statically as tools.<ns>.<tool>(...) or tools["ns-name"].tool(...);
    each is authorized once at creation to run unattended. A shell command still
    running at its timeout is stopped and the call throws; it never moves to the
    background. Receives input = { state, now, runs, args } (also globals): state
    starts null, now is epoch ms, runs counts earlier runs. Event triggers also
    receive input.event = { id, timestamp, data }; data follows the event type's
    payloadSchema. Return nothing, or { state?, done?, send? }. JSON state is kept
    for the next run; done: true stops. lastOutput shows the delivery target and any
    logs. Return at most one send per run. { send: { prompt } } steers the creating
    session; { send: { prompt, to: { subagent, model? } } } starts a permitted child
    that does not report back, where model "providerID/modelID" (or
    "providerID/modelID#variant") picks the child's model. No session IDs. Omit send
    to stay quiet. A rejected send commits neither state nor done. Example code
    string: if (runs < 2) return; return { done: true, send: { prompt: "Three checks
    elapsed. Review the build." } }
    """

    type: Literal["code"]

    args: Optional[object] = None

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
