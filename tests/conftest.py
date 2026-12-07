import pytest

from app import create_app


@pytest.fixture
def app():
    # Configuración "testing": base de datos en memoria, nunca la de instance/.
    return create_app("testing")


@pytest.fixture
def client(app):
    with app.test_client() as c:
        yield c
