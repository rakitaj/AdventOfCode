import pytest
from src.aoc2026.day04 import PatternMinimizer, check_pattern

# 3 + 2 + 5 + 4 + 1 + 1

@pytest.mark.parametrize("pattern, expected", [
    ("rgbrgbrgbr", 3),
    ("?rv", 2),
    ("o??v???y", 5),
    ("??bg?v??", 4),
    ("??b?????", 1),
    ("???", 1)
])
def test_pattern_minimizer(pattern: str, expected: int):
    minimizer = PatternMinimizer(pattern)
    assert minimizer.find_min_pattern_length() == expected