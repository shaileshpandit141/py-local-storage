from py_local_storage import LocalStorage


def test_local_storage_instance(local_storage: LocalStorage[str]) -> None:
    assert isinstance(local_storage, LocalStorage)
    assert len(local_storage.data) == 0
