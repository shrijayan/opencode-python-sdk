# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["SessionContextUsageBucketID"]

SessionContextUsageBucketID: TypeAlias = Literal[
    "codemode",
    "files",
    "shell",
    "agents",
    "media",
    "compaction",
    "notices",
    "skills",
    "agents_global",
    "agents_local",
    "mcp",
    "cm_catalog",
    "baseline",
    "reasoning",
    "chat",
]
