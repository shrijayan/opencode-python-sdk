# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Iterable, Optional
from typing_extensions import Required, TypedDict

from .shared_params.session_message_id import SessionMessageID
from .shared_params.session_inbox_delivery import SessionInboxDelivery
from .shared_params.prompt_agent_attachment import PromptAgentAttachment
from .shared_params.prompt_input_file_attachment import PromptInputFileAttachment
from .shared_params.prompt_input_skill_attachment import PromptInputSkillAttachment

__all__ = ["SessionPromptParams"]


class SessionPromptParams(TypedDict, total=False):
    text: Required[str]

    id: Optional[SessionMessageID]
    """
    Sending the same ID again returns the original item instead of adding a second
    one, so retries are safe. Reusing it in another session or for another kind of
    item fails with 409.
    """

    agents: Iterable[PromptAgentAttachment]

    delivery: Optional[SessionInboxDelivery]

    files: Iterable[PromptInputFileAttachment]

    metadata: Dict[str, object]
    """Stored on the message. The model doesn't see it."""

    resume: Optional[bool]
    """
    false adds the message to the inbox without starting the agent; it is delivered
    the next time the session runs.
    """

    skills: Iterable[PromptInputSkillAttachment]
