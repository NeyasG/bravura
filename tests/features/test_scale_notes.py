from fastapi.testclient import TestClient
from pytest_bdd import given, scenario


@scenario("scales.feature", "C Major")
def test_scales():
    pass


@given("I'm on the scale page")
def scale_page(client: TestClient):
    assert client.get("/scales").status_code == 200
