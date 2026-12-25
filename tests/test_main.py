from fastapi.testclient import TestClient

from app.main import app

client = TestClient(app)


def test_health():
    response = client.get("/health")

    assert response.status_code == 200
    assert response.json() == {"status": "ok"}


def test_hello():
    assert client.get("/hello").json() == {"message": "Hello, World!"}
    assert client.get("/hello", params={"name": "Amy"}).json() == {"message": "Hello, Amy!"}


def test_hello_rejects_an_empty_name():
    assert client.get("/hello", params={"name": ""}).status_code == 422
