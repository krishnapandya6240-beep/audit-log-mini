
import os, tempfile, pytest

@pytest.fixture(autouse=True)
def temp_db(monkeypatch):
    fd, path = tempfile.mkstemp()
    monkeypatch.setenv("DB_PATH", path)
    yield
    os.close(fd)
    os.remove(path)
