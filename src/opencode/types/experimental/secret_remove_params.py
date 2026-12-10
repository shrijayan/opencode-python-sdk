# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Required, Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.project_id import ProjectID
from ..shared_params.env_secret_name import EnvSecretName
from ..shared_params.env_secret_scope import EnvSecretScope

__all__ = ["SecretRemoveParams"]


class SecretRemoveParams(TypedDict, total=False):
    name: Required[EnvSecretName]
    """POSIX-style uppercase environment variable name (e.g. ELEVENLABS_API_KEY)."""

    scope: Required[EnvSecretScope]

    project_id: Annotated[Optional[ProjectID], PropertyInfo(alias="projectID")]
