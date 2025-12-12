import math
from collections import defaultdict

class UnionFind:
    def __init__(self, n):
        self.parent = list(range(n))
        self.rank = [0] * n
    
    def find(self, x):
        if self.parent[x] != x:
            self.parent[x] = self.find(self.parent[x])
        return self.parent[x]
    
    def union(self, x, y):
        px, py = self.find(x), self.find(y)
        if px == py:
            return False
        if self.rank[px] < self.rank[py]:
            px, py = py, px
        self.parent[py] = px
        if self.rank[px] == self.rank[py]:
            self.rank[px] += 1
        return True
    
    def get_component_sizes(self):
        components = defaultdict(int)
        for i in range(len(self.parent)):
            root = self.find(i)
            components[root] += 1
        return list(components.values())

def distance(p1, p2):
    return math.sqrt((p1[0] - p2[0])**2 + (p1[1] - p2[1])**2 + (p1[2] - p2[2])**2)

def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    
    # Parse junction box positions
    boxes = []
    for line in lines:
        if line:
            x, y, z = map(int, line.split(','))
            boxes.append((x, y, z))
    
    n = len(boxes)
    
    # Calculate all pairwise distances
    edges = []
    for i in range(n):
        for j in range(i + 1, n):
            dist = distance(boxes[i], boxes[j])
            edges.append((dist, i, j))
    
    # Sort by distance
    edges.sort()
    
    # Part 1: Connect the first 1000 pairs
    uf1 = UnionFind(n)
    connections = min(1000, len(edges))
    
    for k in range(connections):
        dist, i, j = edges[k]
        uf1.union(i, j)
    
    # Get component sizes
    sizes = uf1.get_component_sizes()
    sizes.sort(reverse=True)
    
    # Multiply the three largest
    part1 = sizes[0] * sizes[1] * sizes[2]
    
    # Part 2: Keep connecting until all boxes are in one circuit
    uf2 = UnionFind(n)
    last_i, last_j = 0, 0
    num_components = n
    
    for k in range(len(edges)):
        dist, i, j = edges[k]
        if uf2.union(i, j):
            last_i, last_j = i, j
            num_components -= 1
            # Check if all are in one circuit
            if num_components == 1:
                break
    
    # Multiply X coordinates of the last connected pair
    part2 = boxes[last_i][0] * boxes[last_j][0]
    
    print(f"Part 1: {part1}")
    print(f"Part 2: {part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day8.txt")
