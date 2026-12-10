# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import Annotated, TypedDict

from ..._utils import PropertyInfo
from ..shared_params.project_id import ProjectID
from ..shared_params.env_secret_scope import EnvSecretScope

__all__ = ["SecretListParams"]


class SecretListParams(TypedDict, total=False):
    project_id: Annotated[Optional[ProjectID], PropertyInfo(alias="projectID")]
    """Optional project ID to include project-scoped secrets alongside global secrets."""

    scope: Optional[EnvSecretScope]
    """Optional scope filter: global or project."""
