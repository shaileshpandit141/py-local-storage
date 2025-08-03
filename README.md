# py-local-storage

A simple, type-safe local storage utility for Python projects.

## Features

- Generic, type-annotated local storage class
- JSON file-based persistence
- Metadata support for stored data
- Easy integration with pytest for testing

## Installation

using uv:

```sh
uv add install py-local-storage
```

using pip:

```sh
pip install py-local-storage
```

## Usage

```python
from py_local_storage import LocalStorage

storage = LocalStorage(
    path="data.json",
    metadata={
        "title": "user records",
        "description": "some user records description...",
    }
)

storage.write(id=1, name="shailesh", age=26)
print(storage.data)
```

## Testing

Run all tests with:

```sh
pytest
```

## Project Structure

- `src/py_local_storage/` – Main package code
- `tests/` – Test suite and fixtures

## License

This project is licensed under the MIT License. See the [LICENSE](LICENSE) file for details.
