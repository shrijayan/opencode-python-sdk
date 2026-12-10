# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Union
from typing_extensions import TypeAlias

from .automation_trigger_at import AutomationTriggerAt
from .automation_trigger_cron import AutomationTriggerCron
from .automation_trigger_event import AutomationTriggerEvent
from .automation_trigger_every import AutomationTriggerEvery

__all__ = ["AutomationTrigger"]

AutomationTrigger: TypeAlias = Union[
    AutomationTriggerAt, AutomationTriggerEvery, AutomationTriggerCron, AutomationTriggerEvent
]
