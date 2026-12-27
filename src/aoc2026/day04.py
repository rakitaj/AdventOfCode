from src.common.dataload import Answers, DataLoader

def check_pattern(pattern: str, offset: int, tracked: list[str]) -> bool:
    for i in range(len(tracked)):
        if offset + i >= len(pattern):
            break
        c = pattern[offset + i]
        if tracked[i] == "?":
            tracked[i] = c
        elif tracked[i] != c:
            return False
    return True

class PatternMinimizer:
    def __init__(self, pattern: str):
        self.pattern = pattern

    def check(self, n: int) -> bool:
        tracked = ["?"] * n
        for i in range(len(self.pattern)):
            c = self.pattern[i]
            if tracked[i % n] == "?":
                tracked[i % n] = c
            elif c == "?":
                continue
            elif tracked[i % n] != c:
                return False
        return True

    def find_min_pattern_length(self) -> int:
        for n in range(1, len(self.pattern) + 1):
            if self.check(n):
                return n
        return len(self.pattern)

class Day04Answers(Answers):
    def __init__(self):
        loader = DataLoader(2026, "day04.txt")
        self.data = loader.readlines_str(trim_newlines=True)

    def part1(self) -> str:
        total = 0
        for line in self.data:
            pattern_minimizer = PatternMinimizer(line)
            total += pattern_minimizer.find_min_pattern_length()
        return str(total)

    def part2(self) -> str:
        pattern_minimizer = PatternMinimizer("".join(self.data))
        return str(pattern_minimizer.find_min_pattern_length())
