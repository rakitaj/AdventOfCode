from collections.abc import Callable
from src.common.dataload import Answers, DataLoader

# [9] [*9] [/2] [1->9] [oct] [bksp]
def parse_operation(raw_op: str) -> Callable[[int], int]:
    op = raw_op.strip("[]")
    if op.startswith("*"):
        factor = int(op[1:])
        return lambda x: x * factor
    elif op.startswith("/"):
        divisor = int(op[1:])
        return lambda x: x // divisor
    elif "->" in op:
        xa, xb = op.split("->")
        def op_replace(orig: int, a: str, b: str) -> int:
            orig_str = str(orig)
            result = orig_str.replace(a, b)
            return int(result)
        return lambda x: op_replace(x, xa, xb)
    elif op == "oct":
        return lambda x: int(oct(x)[2:])
    elif op == "bksp":
        return lambda x: x // 10
    else:
        return lambda x: x * 10 + int(op)

class Day05Answers(Answers):
    def __init__(self):
        loader = DataLoader(2026, "day05.txt")
        self.data = loader.read()

    def part1(self) -> str:
        return ""

    def part2(self) -> str:
        return ""
