# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Dict, Union, Optional
from typing_extensions import TypeAlias, TypedDict

__all__ = ["ConfigUpdateParams", "Experimental"]


class ConfigUpdateParams(TypedDict, total=False):
    agents: Dict[str, object]

    experimental: Experimental

    shell: Optional[str]


class ExperimentalTyped(TypedDict, total=False):
    env_secrets: Optional[bool]

    mcp_apps: Optional[bool]


Experimental: TypeAlias = Union[ExperimentalTyped, Dict[str, object]]
