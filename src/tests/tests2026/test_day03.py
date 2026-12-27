import pytest
from src.common.grid import Grid
from src.aoc2026.day03 import is_tree_square, count_tree_squares

one_square_1 = """#...#
.....
.....
.....
#...#""".splitlines()

one_square_2 = """#.###
.##.#
##.##
.#.#.
.##.#""".splitlines()

five_squares = """#.#.#
.....
#.#.#
.....
#.#.#""".splitlines()

def test_data_1_square():
    grid = Grid.from_strings_no_spaces(one_square_1)
    all_trees = {(x, y) for y in range(grid.y_size) for x in range(grid.x_size) if grid.get(x, y) == "#"}
    assert is_tree_square((0, 0), 4, all_trees) == True
    assert is_tree_square((1, 1), 2, all_trees) == False
    assert is_tree_square((0, 0), 3, all_trees) == False
    assert is_tree_square((1, 1), 3, all_trees) == False

@pytest.mark.parametrize("data_var, expected", [
(one_square_1, 1), (one_square_2, 1), (five_squares, 5)])
def test_count_squares(data_var, expected: int):
    grid = Grid.from_strings_no_spaces(data_var)
    assert count_tree_squares(grid) == expected