# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Optional
from typing_extensions import TypedDict

from ..shared_params.blob_metadata import BlobMetadata

__all__ = ["BlobUpdateParams"]


class BlobUpdateParams(TypedDict, total=False):
    metadata: Optional[BlobMetadata]
    """Replaces the blob's metadata. At most 100 KB as JSON."""

    name: Optional[str]
