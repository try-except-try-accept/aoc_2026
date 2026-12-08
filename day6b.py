from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod, sqrt
from helpers import *
import numpy as np
PP_ARGS = False, False #rotate, cast int

'''
4--9--2
|  |  |
1--6--5
|  |  |
3--8--7



'''

DAY = 6
TEST_DELIM = "---"
FILE_DELIM = "\n"
TESTS = """7-8
6-9,8
1-4,6
5-7,6,2
9-2,4
3-1
8-3///6
"""

DEBUG = True

def find_every_shortest_path(origin, graph):

    print(f" finding shortest path between {origin} and {len(graph)} other nodes")
 

    origin.visited = True
    origin.distance = 0
    

    visited = set()
    
    q = []
    q.append(origin)

    def get_next_node(q):
        distance = INF

        for node in q:
            
            if node.distance < distance:
                distance = node.distance
                next_node = node

        q.remove(next_node)
        return next_node

    while len(visited) != len(graph):

        node = get_next_node(q)

        for neighbour in node.connections:
            
            if neighbour.visited:
                continue

            new_distance = node.distance + 1

            if new_distance < neighbour.distance:
                neighbour.prev = node
                neighbour.distance = new_distance
                q.append(neighbour)

        visited.add(node)
        node.visited = True

    return {node.id:node.prev for node in graph.values()}

def trace_path(node, other):

    current = other
    yield current
    while current is not node:
        current = current.prev
        yield current

        




class Light:
    def __init__(self, id):
        self.id = id
        self.connections = set()
        self.visited = False
        self.distance = INF
        self.prev = None

    def reset(self):
        self.visited = False
        self.distance = INF
        self.prev = None

    def __lt__(self, other):
        if self.id < other.id:
            return True
        return False

    def __repr__(self):
        return f"{self.id}"

    def add_connection(self, other_light):
        self.connections.add(other_light)
        other_light.connections.add(self)

    def num_conns(self):
        return len(self.connections)

def find_corners(working, untangled):

    if len(untangled) == 0:
 
        return {light for light in working.values() if light.num_conns() == 2}
    else:
        remaining = set(working.values()).difference(untangled)
        print("remaining", remaining)
        
  
        return {light for light in remaining if len(light.connections.intersection(untangled)) == 2}

def get_or_make_light(id, circuit):
    light = circuit.get(id)
    if light is None:
        light = Light(id)
        circuit[id] = light
    return light

def add_sides_to_grid(untangled, grid, sides, inset, working, prev_top_left=None):
    last = None
    orientations = [(0, 1), (1, 0), (0, -1), (-1, 0)]
    y, x = inset, inset
    while sides:
        yc, xc = orientations.pop(0)
        print(f"Which side next? We know the last light was {last} {type(last)}")
        if last == None:
            if len(untangled) == 0:
                next_side = sides.pop(0)
            else:
                top_left_connect = set((grid[inset-1][inset], grid[inset][inset-1]))
                for i in range(len(sides)):
                    if len(sides[i][0].connections.intersection(top_left_connect)) == 2:
                        next_side = sides.pop(i)
                        break
                    if len(sides[i][-1].connections.intersection(top_left_connect)) == 2:
                        next_side = sides.pop(i)
                        next_side = reversed(next_side)
                        break
        else:
            for i in range(len(sides)):
                if sides[i][0] == last:
                    next_side = sides.pop(i)
                    break
                elif sides[i][-1] == last:
                    next_side = list(reversed(sides.pop(i)))
                    break
                    
        
        
        
        
        

        for light in next_side:
        
            grid[y][x] = light
            print(type(light))
       
            x += xc
            y += yc
            untangled.add(light)

        x -= xc
        y -= yc

        last = light

    for row in grid:
        print("".join(str(light).ljust(5, "-") for light in row))
        print("    ".join("|" for _ in row))


    return untangled, grid, prev_top_left


def solve(data):
    count = 0

    circuit = {}

    for row in data:
        id_, conns = row.split("-")
        id_ = int(id_)
        new_light = get_or_make_light(id_, circuit)
        for other_light_id in map(int, conns.split(",")):
            other_light = get_or_make_light(other_light_id, circuit)
            new_light.add_connection(other_light)

        circuit[id_] = new_light

    prev_top_left = None


    working = circuit.copy()

    total_lights = len(circuit)

    print(total_lights)

    side = int(sqrt(len(circuit)))

    grid = [["?" for _ in range(side)] for _ in range(side)]

    inset = 0

    prev_corners = None

    untangled = set()

    while len(untangled) <= len(working.keys()):
        
        known_sides = []
        print(f" circuit size {len(working)}")
    
        print(f" now untangled {len(untangled)}")
        corners = find_corners(working, untangled)
        print("Found corners: ", corners)

        if len(corners) == 0:
            break

        found = set()

        for this_corner in corners:
            for that_corner in corners:
                if this_corner == that_corner:  continue

                if (this_corner, that_corner) in found:
                    continue

                found.add((that_corner, this_corner))
   
                paths = find_every_shortest_path(this_corner, working)
      
    
                path = list(trace_path(this_corner, that_corner))
                if len(path) == side:
                    known_sides.append(path)
                    print(f"To get from {this_corner} to {that_corner} you go via {path}")
             

                [light.reset() for light in circuit.values()]


                print(f"known sides {known_sides}")
              

        untangled, grid, prev_top_left = add_sides_to_grid(untangled, grid, known_sides, inset, working, prev_top_left)
        side -= 2
        inset += 1
        

    for y, row in enumerate(grid):
        for x, cell in enumerate(row):
            for yc, xc in ((1,0), (0,1), (-1,0), (0,-1)):
                nx = x + xc
                ny = y + yc

                if ny < 0 or nx < 0:
                    continue
                if ny == len(grid) or nx == len(grid):
                    continue

                neighbour = grid[ny][nx]

                if neighbour not in cell.connections:
                    print(f"Grid malformed, as {neighbour} should not be connected to {cell}")
            



if __name__ == "__main__":
    p = PuzzleHelper(DAY, TEST_DELIM, FILE_DELIM, DEBUG, PP_ARGS)

    try:
        if True: # p.check(TESTS, solve):
            puzzle_input = p.load_puzzle()
            puzzle_input = p.pre_process(puzzle_input, *PP_ARGS)
            print("FINAL ANSWER: ", solve(puzzle_input))
    except Exception as e:
        p.log.close()
        raise e

        
