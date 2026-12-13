from fastapi.testclient import TestClient
from pytest_bdd import given, parsers, scenario, then, when


@scenario("scales.feature", "C Major")
def test_scales():
    pass


@given("I'm on the scale page")
def load_scale_page(client: TestClient):
    assert client.get("/scales").status_code == 200


@when("I choose the scale c major", target_fixture="scale_response")
def choose_scale(client: TestClient):
    return client.get("/scales", params={"root": "c", "scale_type": "major"})


def split_notes(note_str: str):
    return [note.strip() for note in note_str.split(",")]


@then(
    parsers.parse("I see the notes in this order {notes}"),
    converters={"notes": split_notes},
)
def check_scale_notes(scale_response, notes):
    assert ", ".join(notes) in scale_response.text
