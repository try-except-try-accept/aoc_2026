from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod
from helpers import *

PP_ARGS = False, False #rotate, cast int

DAY = 4
TEST_DELIM = "---"
FILE_DELIM = "\n"
TESTS = """rgbrgbrgbr
?rv
o??v???y
??bg?v??
??b?????
???///16
"""

DEBUG = True

def barcode_verified(instruction, barcode):

    instruction_rep = instruction*len(barcode)

    return match(barcode, instruction_rep) is not None

    q = list(instruction)
    barcode = list(barcode)
    while barcode:
        b = barcode.pop(0)
        i = q.pop(0)
        if b != "?" and b != i:
            return False

        if len(q) == 0:
            q = list(instruction)
    return True

def sort_instructions(new_instruction):
    return sorted(new_instruction, key=lambda x: "roygbv".index(x))


def make_instruction(barcode, instruction, instructions_found):

    instruction = cache.get(barcode)
    if instruction is None:
        instruction = ""
    else:
        print("started with", instruction)


    q = [instruction]

   
    while True:
        instruction = q.pop(0)

        if instruction and barcode_verified(instruction, barcode):

            return instruction
        

        for i in instructions_found:
            new_instruction = instruction+i
            
            if len(new_instruction) <= len(barcode): # in_order(new_instruction):
                q.append(new_instruction)

        
cache = {}

def solve(data):
    count = 0
    i = 0
    for barcode in data:
        print(i)
        i += 1
        instructions_found = set(barcode)
        try:
            instructions_found.remove("?")
        except KeyError:
            pass

        if len(instructions_found) == 0:
            count += 1
            continue

        instruction = make_instruction(barcode.replace("?", "."), "", sort_instructions(instructions_found))
        cache[barcode] = instruction
        count += len(instruction)

        
    

    return count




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

        
