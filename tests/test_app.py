
import pytest

from app import create_app
from app.routes import todos


@pytest.fixture
def app():
    class TestConfig:
        TESTING = True
        SECRET_KEY = "test-secret"

    todos.clear()

    app = create_app(TestConfig)

    yield app

    # Очистка после каждого теста
    todos.clear()


@pytest.fixture
def client(app):
    return app.test_client()


def test_home_page(client):
    response = client.get("/")

    assert response.status_code == 200
    assert b"My Todo App" in response.data


def test_health_endpoint(client):
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json == {"status": "healthy"}


def test_add_todo(client):
    response = client.post(
        "/add",
        data={"title": "Learn Flask"},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Learn Flask" in response.data


def test_add_empty_todo(client):
    response = client.post(
        "/add",
        data={"title": "   "},
        follow_redirects=True
    )

    assert response.status_code == 200
    assert b"Learn Flask" not in response.data
    assert "Пока нет задач".encode("utf-8") in response.data
