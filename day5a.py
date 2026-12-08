from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod
from helpers import *

PP_ARGS = False, False #rotate, cast int

DAY = 5
TEST_DELIM = "---"
FILE_DELIM = "\n"
TESTS = """[9] [*9] [/2] [1->9] [oct] [bksp]///4268
"""

DEBUG = True

def apply_key(screen, k):
    f = k[0]
    print(f, k, screen, type(screen), "CECK")
    if k == "oct":
        screen = oct(screen)[2:]
    elif k == "bksp":
        if screen < 10:
            screen = 0
        else:
            screen = str(screen)[:-1]
    elif f == k and screen == 0:
        screen = k   
    else:
        try:
            try_eval = f"{screen}{k}"
            screen = eval(try_eval)
        except Exception as e:
            # print(f"applying key {k} to screen {screen}")
            # print(try_eval)
            # input(e)
            old, new = k.split("->")
            screen = str(screen).replace(old, new)
    
    return int(screen)

def solve(data):
    screen = 0

    keys = data[0].replace("[", "").replace("]", "").replace("/", "//").split()

    possible = {}

    for k1 in keys:
        for k2 in keys:
            for k3 in keys:
                screen = 0
                for press in (k1, k2, k3):
                    screen = apply_key(screen, press)
                    
                    possible[screen] = "".join([k1, k2, k3])
        
    for k in sorted(possible.keys()):
        print(f"{k}: {possible[k]}")

    return sum(possible.keys())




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

        
