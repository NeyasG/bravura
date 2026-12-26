from bs4 import BeautifulSoup
from fastapi.testclient import TestClient
from pytest_bdd import given, parsers, scenarios, then, when

scenarios("scales.feature")


@given("I'm on the scale page")
def load_scale_page(client: TestClient):
    assert client.get("/scales").status_code == 200


@when(
    parsers.parse("I choose the scale {root} {scale_type}"),
    target_fixture="scale_response",
)
def choose_scale(client: TestClient, root, scale_type):
    return client.get("/scales", params={"root": root, "scale_type": scale_type})


def split_notes(note_str: str):
    return [note.strip() for note in note_str.split(",")]


@then(
    parsers.parse("I see the notes in this order {notes}"),
    converters={"notes": split_notes},
)
def check_scale_notes(scale_response, notes):
    soup = BeautifulSoup(scale_response.text, features="html.parser")
    response_notes = [note.text for note in soup.select("li")]
    assert notes == response_notes
