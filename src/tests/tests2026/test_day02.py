import pytest
from src.aoc2026.day02 import calculate_distance


@pytest.mark.parametrize("path, expected", [
    ("obbvb", 16),
    ("roygbv", 11),
    ("vbgyor", 30),
    ("vvvvvv", 35)
])
def test_calculate_distance(path, expected):
    from src.aoc2026.day02 import calculate_distance
    assert calculate_distance(path) == expected