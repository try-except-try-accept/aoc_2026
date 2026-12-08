from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod
from helpers import *

PP_ARGS = False, False #rotate, cast int

DAY = 8
TEST_DELIM = "---"
FILE_DELIM = "\n"
TESTS = """Seed: abcde
Password start: 60
Password length: 8///dceacbed"""

DEBUG = True


def solve(data):
    seed = data[0].split()[-1]
    start = int(data[1].split()[-1])
    length = int(data[2].split()[-1])
    n = 1
    while len(seed) <= start + length + 1:
        seed += "".join(reversed(seed[n-1:n-1+n]))
        n += 1
        print(f"""Step {n}:
        {seed}""")

    print(f"final seed {len(seed)}, need {length} chars from {start} ")
    return seed[start-1:start-1+length]



if __name__ == "__main__":
    p = PuzzleHelper(DAY, TEST_DELIM, FILE_DELIM, DEBUG, PP_ARGS)

    try:
        if p.check(TESTS, solve):
            puzzle_input = p.load_puzzle()
            puzzle_input = p.pre_process(puzzle_input, *PP_ARGS)
            print("FINAL ANSWER: ", solve(puzzle_input))
    except Exception as e:
        p.log.close()
        raise e

        
