from typing import Generic, TypedDict

from ._generic import T
from ._metadata import MetaDataDict


class FileDict(TypedDict, Generic[T]):
    metadata: MetaDataDict
    data: dict[str, T]
