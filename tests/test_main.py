from fastapi.testclient import TestClient


def test_read_main(client: TestClient):
    response = client.get("/")
    assert response.status_code == 200
    assert response.json() == {"msg": "Hello World"}


def test_ask_to_choose_a_scale(client: TestClient):
    response = client.get("/scales")
    assert "Choose a scale" in response.text
