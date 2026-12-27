import pytest
from src.aoc2026.day05 import parse_operation

@pytest.mark.parametrize("raw_op, input_value, expected", [
    ("[9]", 0, 9),
    ("[*9]", 2, 18),
    ("[/2]", 10, 5),
    ("[1->9]", 123, 923),
    ("[oct]", 10, 12),
    ("[bksp]", 123, 12),
    ("[*9]", 0, 0),
    ("[/2]", 1, 0),
    ("[1->9]", 111, 999),
    ("[oct]", 8, 10),
    ("[bksp]", 5, 0),
])
def test_parse_operation(raw_op: str, input_value: int, expected: int):
    op = parse_operation(raw_op)
    assert op(input_value) == expected