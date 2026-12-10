# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import List
from typing_extensions import TypeAlias

from ..shared.env_secret_summary import EnvSecretSummary

__all__ = ["SecretListResponse"]

SecretListResponse: TypeAlias = List[EnvSecretSummary]
