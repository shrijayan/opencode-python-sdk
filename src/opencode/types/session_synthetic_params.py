# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Optional
from typing_extensions import Required, TypedDict

from .shared_params.session_message_id import SessionMessageID
from .shared_params.session_inbox_delivery import SessionInboxDelivery

__all__ = ["SessionSyntheticParams"]


class SessionSyntheticParams(TypedDict, total=False):
    text: Required[str]

    id: Optional[SessionMessageID]
    """
    Sending the same ID again returns the original item instead of adding a second
    one, so retries are safe. Reusing it in another session or for another kind of
    item fails with 409.
    """

    delivery: Optional[SessionInboxDelivery]

    description: Optional[str]
    """Short label shown in the transcript instead of the full text."""

    metadata: Dict[str, object]
    """Stored on the message. The model doesn't see it."""

    resume: Optional[bool]
    """
    false adds the message to the inbox without starting the agent; it is delivered
    the next time the session runs.
    """
