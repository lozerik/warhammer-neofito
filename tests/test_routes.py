import pytest
from app import create_app
@pytest.fixture
def client():
    app = create_app("testing")
    app.config["TESTING"] = True
    with app.test_client() as c:
        yield c
def test_home(client):
    assert client.get("/").status_code == 200
def test_facciones(client):
    assert client.get("/facciones/").status_code == 200
