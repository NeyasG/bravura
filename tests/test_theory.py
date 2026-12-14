import pytest

from bravura.theory import Root, ScaleType, notes_of_scale

EXPECTED_SCALE_CASES = [
    (
        Root.C,
        ScaleType.MAJOR,
        [
            "C",
            "D",
            "E",
            "F",
            "G",
            "A",
            "B",
        ],
    ),
    (
        Root.A,
        ScaleType.MINOR,
        [
            "A",
            "B",
            "C",
            "D",
            "E",
            "F",
            "G",
        ],
    ),
]


@pytest.mark.parametrize("root, scale_type, expected", EXPECTED_SCALE_CASES)
def test_scale_notes(root, scale_type, expected):
    assert notes_of_scale(root, scale_type) == expected
