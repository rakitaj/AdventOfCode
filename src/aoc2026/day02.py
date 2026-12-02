from src.common.dataload import Answers, DataLoader
from collections import Counter

mapping = {
    "r": 0,
    "o": 1,
    "y": 2,
    "g": 3,
    "b": 4,
    "v": 5
}

def calc_length(current_char: str, next_char: str) -> int:
    d = mapping[next_char] - mapping[current_char]
    if d > 0:
        return d
    else:
        return 6 + d

def calculate_distance(path: str) -> int:
    distance = 0
    current = "r"
    for i, c in enumerate(path):
        distance += calc_length(current, c)
        current = c
    return distance


def calculate_distance_part2(path: str) -> int:
    distance = 0
    current = "r"
    while len(path) > 0:
        best_score = 0
        best_index = 0
        for i, c in enumerate(path):
            if best_score == 6:
                break
            score = calc_length(current, c)
            if score > best_score:
                best_score = score
                best_index = i
        distance += best_score
        current = path[best_index]
        path = path[:best_index] + path[best_index+1:]
    return distance

class Day02Answers(Answers):
    def __init__(self):
        loader = DataLoader(2026, "day02.txt")
        self.data = loader.read().strip()

    def part1(self) -> str:
        return str(calculate_distance(self.data))

    def part2(self) -> str:
        return str(calculate_distance_part2(self.data))
