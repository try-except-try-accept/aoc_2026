from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod
from helpers import *

PP_ARGS = False, False #rotate, cast int

DAY = 3
TEST_DELIM = "---"
FILE_DELIM = "\n"
TESTS = """#...#
.....
.....
.....
#...#///1
---
.#...
....#
.....
#....
...#.///1
---
..#..
.....
#...#
.....
..#..///1
---
....#..
.......
#......
.......
......#
.......
..#....///1
---
#..#..#
.......
.......
#..#..#
.......
.......
#..#..#///6
---
..#....
....#..
.#....#
...#...
#....#.
..#....
....#..///6
---
#.###
.##.#
##.##
.#.#.
.##.#///5
#######
#######
#######
#######
#######
#######
#######///196"""

DEBUG = True

def find_vertices(square):
    points = set()
    for y, row in enumerate(square):
        for x, cell in enumerate(row):
            if cell == "#":
                if (x,y) not in points:
                    points.add((y,x))
    return points

def find_pairs(points):
    pairs = set()
    for p in points:
        for p2 in points:
            if p == p2:
                continue
            if (p2, p) not in pairs:
                pairs.add((p, p2))
    return pairs

def find_squares(pairs, square):

    height = len(square)
    width = len(square[0])
    squares = set()

    '''
x0123456
0....#..
1.......
2#......
3.......
4......#
5.......
6..#....

0, 4 and 2, 0

y_diff is 2.
x_diff is 4.

0, 4 + x_diff on the y
0, 4 + x_diff / 2 on the x

4, 6.

2, 0 + x_diff on the y
2, 0 + x_diff / 2 on the x

6, 2

6, 2 and 4, 6

'''

    for p1, p2 in pairs:
        print("test", p1, p2)
        y_diff = p2[0] - p1[0]
        x_diff = p1[1] - p2[1]

        n1y = p1[0] + x_diff
        n1x = p1[1] + x_diff // 2

        n2y = p2[0] + x_diff
        n2x = p2[1] + x_diff // 2

        p3 = n1y, n1x
        p4 = n2y, n2x

        try:
            if square[n1y][n1x] == square[n2y][n2x] == "#":

                squares.add((p1, p2, p3, p4))
                print(f"found a square with vertices {p1} {p2} {p3} {p4}")
        except IndexError:
            pass

    print(squares)
    input()
    return len(squares)
        

def solve(data):
    count = 0

    points = find_vertices(data)
    pairs = set(find_pairs(points))
    print(pairs)
    input()
    count = find_squares(pairs, data)


    print("\n".join(data))
    print(f"found {pairs} pairs")
        

        
    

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

        
