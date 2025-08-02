import json
from pathlib import Path
from typing import Generic

from py_local_storage.abstractions import BaseLocalStorage
from py_local_storage.types import FileDict, MetadataDict, T


class LocalStorage(BaseLocalStorage[T], Generic[T]):
    def __init__(
        self,
        path: str | Path,
        metadata: MetadataDict,
        *,
        auto_save: bool = True,
    ) -> None:
        super().__init__(path=path, metadata=metadata, auto_save=auto_save)

    def _load(self) -> None:
        with self._path.open("r", encoding="utf-8") as file:
            data: FileDict[T] = json.load(file)
        self._metadata = data["metadata"]
        self._data = data["data"]
