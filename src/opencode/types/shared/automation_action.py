# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .automation_action_code import AutomationActionCode
from .automation_action_shell import AutomationActionShell
from .automation_action_prompt import AutomationActionPrompt

__all__ = ["AutomationAction"]

AutomationAction: TypeAlias = Union[AutomationActionPrompt, AutomationActionCode, AutomationActionShell]
