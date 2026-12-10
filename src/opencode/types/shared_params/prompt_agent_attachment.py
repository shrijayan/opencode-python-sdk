# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing_extensions import Required, TypedDict

from .prompt_mention import PromptMention

__all__ = ["PromptAgentAttachment"]


class PromptAgentAttachment(  # type: ignore[call-arg]
    TypedDict,
    total=False,
    extra_items=object,  # pyright: ignore[reportGeneralTypeIssues]
):
    """An agent @-mentioned in the prompt, such as @explore, to suggest the model use
    it.

    Only the @name in text reaches the model; this records which agent it names and
    doesn't change the session's own agent.
    """

    name: Required[str]

    mention: PromptMention
