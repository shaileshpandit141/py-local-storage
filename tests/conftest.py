import pytest

from py_local_storage import LocalStorage


@pytest.fixture(scope="session")
def local_storage[T]() -> LocalStorage[T]:  # type: ignore  # noqa: PGH003
    instance: LocalStorage[T] = LocalStorage(
        path="tests/data/uers.json",
        metadata={
            "title": "user records",
            "description": "some user records description...",
        },
    )
    return instance
