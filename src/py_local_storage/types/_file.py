from typing import Generic, TypedDict

from ._generic import T
from ._metadata import MetadataDict


class FileDict(TypedDict, Generic[T]):
    metadata: MetadataDict
    data: dict[str, T]
