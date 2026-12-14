from bravura.theory import Root, ScaleType, notes_of_scale


def test_c_major_scale_notes():
    assert notes_of_scale(Root.C, ScaleType.MAJOR) == [
        "C",
        "D",
        "E",
        "F",
        "G",
        "A",
        "B",
    ]
