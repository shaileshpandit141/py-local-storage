import json
from pathlib import Path

from py_local_storage.abstractions import BaseLocalStorage
from py_local_storage.types import FileDict, MetadataDict


class LocalStorage[T](BaseLocalStorage[T]):
    def __init__(
        self,
        path: str | Path,
        metadata: MetadataDict,
        *,
        auto_save: bool = True,
    ) -> None:
        super().__init__(path=path, metadata=metadata, auto_save=auto_save)

    @property
    def metadata(self) -> MetadataDict:
        return self._metadata

    @property
    def data(self) -> dict[str, T]:
        return self._data

    def _create_file(self) -> None:
        if not self._path.exists():
            self._path.touch(exist_ok=True)
        self.save()

    def _load(self) -> None:
        with self._path.open("r", encoding="utf-8") as file:
            data: FileDict[T] = json.load(file)
        self._metadata = data["metadata"]
        self._data = data["data"]

    def save(self) -> None:
        with self._path.open("w", encoding="utf-8") as file:
            file.write(
                json.dumps({"metadata": self._metadata, "data": self._data}, indent=2)
            )

    def write(self, **kwargs: T) -> dict[str, T]:
        if len(kwargs) == 0:
            msg = "Empty kwargs is not supported"
            raise ValueError(msg)

        self._data.update(kwargs)
        if self._auto_save:
            self.save()

        return kwargs
