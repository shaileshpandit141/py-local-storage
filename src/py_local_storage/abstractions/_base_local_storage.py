from abc import ABC, abstractmethod
from pathlib import Path

from py_local_storage.types import MetadataDict


class BaseLocalStorage[T](ABC):
    def __init__(
        self,
        path: str | Path,
        metadata: MetadataDict,
        *,
        auto_save: bool = True,
    ) -> None:
        self._path = path if isinstance(path, Path) else Path(path)
        self._metadata = metadata
        self._auto_save = auto_save
        self._data: dict[str, T] = {}
        self._create_file()
        self._load()

    @property
    @abstractmethod
    def metadata(self) -> MetadataDict:
        raise NotImplementedError

    @property
    @abstractmethod
    def data(self) -> dict[str, T]:
        raise NotImplementedError

    @abstractmethod
    def _create_file(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def _load(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def save(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def write(self, **kwargs: T) -> dict[str, T]:
        raise NotImplementedError
