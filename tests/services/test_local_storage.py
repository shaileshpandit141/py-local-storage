from py_local_storage import LocalStorage


def test_local_storage_instance(local_storage: LocalStorage[str]) -> None:
    assert isinstance(local_storage, LocalStorage)
    assert len(local_storage.data) == 0


def test_write_id_data(local_storage: LocalStorage[int]) -> None:
    write_data = local_storage.write(id=1)

    assert len(local_storage.data) == 1
    assert write_data["id"] == local_storage.data["id"]


def test_write_name_data(local_storage: LocalStorage[str]) -> None:
    write_data = local_storage.write(name="shailesh")

    assert len(local_storage.data) == 2
    assert write_data["name"] == local_storage.data["name"]


def test_write_age_data(local_storage: LocalStorage[int]) -> None:
    write_data = local_storage.write(age=26)

    assert len(local_storage.data) == 3
    assert write_data["age"] == local_storage.data["age"]
