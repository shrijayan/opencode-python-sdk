# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .automation_code_action_input import AutomationCodeActionInput
from .automation_shell_action_input import AutomationShellActionInput
from .automation_prompt_action_input import AutomationPromptActionInput

__all__ = ["AutomationActionInput"]

AutomationActionInput: TypeAlias = Union[
    AutomationPromptActionInput, AutomationCodeActionInput, AutomationShellActionInput
]
