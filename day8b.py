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
Password length: 8///edebcaac"""

DEBUG = True


def solve(data):
    seed = data[0].split()[-1]
    start = int(data[1].split()[-1]) + 100000000000000
    length = int(data[2].split()[-1])
    n = 1
    extensions = []
    while len(seed) <= start + length + 1:
        extension = "".join(reversed(seed[0:n]))

        if len(extension) > 1 and extension in seed:
            print("rep found")
            print(extension)
            print(seed)
            input()
            break
        seed += extension
        seed = seed[1:]
        n += 1
  
        start -= n
  
    rep_start = seed.index(extension)

    new_start = len(extension) % start

    print(extension)
    input()

    final_seed = (extension * length)[new_start+2:new_start+2+length]

    print(f"final seed {len(final_seed)}, need {length} chars from {start} ")
    return final_seed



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

        
