from enum import StrEnum

NOTES = ["A", "A#", "B", "C", "C#", "D", "D#", "E", "F", "F#", "G", "G#"]
MAJOR_SCALE_INTERVALS = [2, 2, 1, 2, 2, 2, 1]
MINOR_SCALE_INTERVALS = [2, 1, 2, 2, 1, 2, 2]


class ScaleType(StrEnum):
    MAJOR = "major"
    MINOR = "minor"


class Root(StrEnum):
    C = "c"
    D = "d"
    E = "e"
    F = "f"
    G = "g"
    A = "a"
    B = "b"


INTERVALS_BY_SCALE_TYPE = {
    ScaleType.MAJOR: MAJOR_SCALE_INTERVALS,
    ScaleType.MINOR: MINOR_SCALE_INTERVALS,
}


def notes_of_scale(root: Root, scale_type: ScaleType) -> list[str]:
    notes_index = NOTES.index(root.upper())
    notes = [NOTES[notes_index]]
    scale_intervals = INTERVALS_BY_SCALE_TYPE[scale_type]
    for interval in scale_intervals[:-1]:
        notes_index += interval
        notes.append(NOTES[notes_index % len(NOTES)])

    return notes
