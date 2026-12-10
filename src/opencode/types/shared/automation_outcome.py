# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["AutomationOutcome"]

AutomationOutcome: TypeAlias = Literal["fired", "late", "skipped", "disabled", "failed", "expired"]
