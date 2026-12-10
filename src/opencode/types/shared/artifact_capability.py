# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing_extensions import Literal, TypeAlias

__all__ = ["ArtifactCapability"]

ArtifactCapability: TypeAlias = Literal[
    "static", "spa", "server-code", "sqlite", "kv", "blob", "cron", "durable-objects"
]
