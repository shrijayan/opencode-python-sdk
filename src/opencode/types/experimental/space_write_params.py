# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from __future__ import annotations

from typing import Iterable
from typing_extensions import Required, TypedDict

from ..shared_params.space_change import SpaceChange

__all__ = ["SpaceWriteParams"]


class SpaceWriteParams(TypedDict, total=False):
    changes: Required[Iterable[SpaceChange]]
