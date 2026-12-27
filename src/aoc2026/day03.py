from src.common.dataload import Answers, DataLoader
from src.common.grid import Grid

def is_tree_square(top_left: tuple[int, int], delta: int, all_trees: set[tuple[int, int]]) -> bool:
    top_right = (top_left[0] + delta, top_left[1])
    bottom_left = (top_left[0], top_left[1] + delta)
    bottom_right = (top_left[0] + delta, top_left[1] + delta)

    return top_left in all_trees and top_right in all_trees \
          and bottom_left in all_trees and bottom_right in all_trees

def count_tree_squares(grid: Grid[str]) -> int:
    all_trees = {(x, y) for y in range(grid.y_size) for x in range(grid.x_size) if grid.get(x, y) == "#"}
    
    count = 0
    for (x, y) in all_trees:
        delta = 1
        while grid.try_get(x + delta, y + delta):
            if is_tree_square((x, y), delta, all_trees):
                count += 1
            delta += 1
    return count


class Day03Answers(Answers):
    def __init__(self):
        loader = DataLoader(2026, "day03.txt")
        self.data = loader.readlines_str(trim_newlines=True)

    def part1(self) -> str:
        grid = Grid.from_strings_no_spaces(self.data)
        return str(count_tree_squares(grid))

    def part2(self) -> str:
        return ""
