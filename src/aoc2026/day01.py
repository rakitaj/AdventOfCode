from src.common.dataload import Answers, DataLoader
from collections import Counter

class Day01Answers(Answers):
    def __init__(self):
        loader = DataLoader(2026, "day01.txt")
        self.data = loader.readlines_int()

    def _inner(self, ascending: bool) -> str:
        freq_dict: dict[int, int] = dict()
        for num in self.data:
            freq_dict[num] = freq_dict.get(num, 0) + 1
        top_3_hits = sorted(freq_dict.items(), key=lambda x: x[1], reverse=not ascending)[:3]
        print(top_3_hits)
        total = top_3_hits[0][0] * top_3_hits[1][0] * top_3_hits[2][0]
        return str(total)

    def part1(self) -> str:
        return self._inner(ascending=False)

    def part2(self) -> str:
        return self._inner(ascending=True)
