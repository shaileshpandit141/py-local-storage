from abc import ABC, abstractmethod
from typing import Generic

from py_local_storage.types import MetaDataDict, T


class BaseLocalStorage(ABC, Generic[T]):
    def __init__(
        self,
        metadata: MetaDataDict,
        *,
        auto_save: bool = True,
    ) -> None:
        self.__metadata = metadata
        self.__auto_save = auto_save
        self.__data: dict[str, T] = {}
        self._load()

    @abstractmethod
    def _load(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def save(self) -> None:
        raise NotImplementedError

    @abstractmethod
    def write(self, key: str, value: object) -> dict[str, T]:
        raise NotImplementedError

    @abstractmethod
    def filter(self, **kwargs: T) -> list[T]:
        raise NotImplementedError
