from re import search, match, findall
from collections import Counter, defaultdict
from itertools import product, combinations, permutations
from math import inf as INF
from math import prod
from helpers import *

PP_ARGS = False, False #rotate, cast int

'''
4--9--2--G
|  |  |  |
1--6--5--E
|  |  |  |
A--B--C--D
|  |  |  |
3--8--7--F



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
            print(f"checking neighbour {neighbour} of node {node}")

            if neighbour.visited:
                continue

            new_distance = node.distance + 1

            if new_distance < neighbour.distance:
                neighbour.prev = node
                neighbour.distance = new_distance
                q.append(neighbour)

        visited.add(node)
        node.visited = True

    return [(node.id, node.distance) for node in graph.values()]


        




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

    def __repr__(self):
        return f"{self.id}"

    def add_connection(self, other_light):
        self.connections.add(other_light)
        other_light.connections.add(self)

    def num_conns(self):
        return len(self.connections)

def find_corners(circuit):
    return {light for light in circuit.values() if light.num_conns() == 2}

def get_or_make_light(id, circuit):
    light = circuit.get(id)
    if light is None:
        light = Light(id)
        circuit[id] = light
    return light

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


    corners = find_corners(circuit)
    print("Found corners: ", corners)

    path_check = {light:set() for light in circuit}

    

    for corner in corners:
        [light.reset() for light in circuit.values()]
        for end, length in find_every_shortest_path(corner, circuit):
            path_check[end].add(length)
            print(f"takes {length} to get from {corner} to {end}")

    
    return [light for light, paths in path_check.items() if len(paths) == 1][0]

    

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

        
