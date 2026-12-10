# File generated from our OpenAPI spec by Ferrule. See CONTRIBUTING.md for details.

from typing import Union
from typing_extensions import TypeAlias

from .blob_file import BlobFile
from .blob_audio import BlobAudio
from .blob_image import BlobImage
from .blob_video import BlobVideo

__all__ = ["BlobInfo"]

BlobInfo: TypeAlias = Union[BlobImage, BlobVideo, BlobAudio, BlobFile]
