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
TESTS = """[9] [*9] [/2] [1->9] [oct] [bksp]///35332647
"""

DEBUG = True

def apply_key(screen, k):
    prev = screen
    f = k[0]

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

    
    nex = int(screen)
    if nex > 9999:
        return prev
    return nex

cache = {}
    

possible = {}

def solve(data):
    screen = 0

    keys = data[0].replace("[", "").replace("]", "").replace("/", "//").split()

   
    paths = [(0, "")]
    poss = {}

    while paths:

        screen, path = paths.pop(0)

        for k in keys:

            ns = apply_key(screen, k)
            if ns != screen:
                np = path + k
                if ns not in poss:
                    poss[ns] = np
                    print(ns)
                    paths.append((ns, np))
        


    return sum(poss.keys())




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

        
