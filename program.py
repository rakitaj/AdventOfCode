from src.common.dataload import Answers
from src.aoc2026 import *


for answers in Answers.__subclasses__():
    day = answers.__module__.split(".")[-1]
    instance = answers() 
    print(f"Advent of Code 2026: {day}-1")
    print(instance.part1())
    print(f"Advent of Code 2026: {day}-2")
    print(instance.part2())
