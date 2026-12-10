# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .space_delta import SpaceDelta
from .space_snapshot import SpaceSnapshot

__all__ = ["SpacePage"]

SpacePage: TypeAlias = Union[SpaceSnapshot, SpaceDelta]
