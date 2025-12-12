def parse_input(content):
    """Parse the input to build an adjacency list"""
    graph = {}
    
    for line in content.strip().split('\n'):
        if not line.strip():
            continue
        
        parts = line.split(':')
        if len(parts) != 2:
            continue
        
        node = parts[0].strip()
        targets = parts[1].strip().split()
        graph[node] = targets
    
    return graph

def count_paths(graph, start, end, visited=None):
    """Count all paths from start to end using DFS"""
    if visited is None:
        visited = set()
    
    # Base case: reached the end
    if start == end:
        return 1
    
    # No outgoing edges
    if start not in graph:
        return 0
    
    # Avoid cycles
    if start in visited:
        return 0
    
    # Mark as visited
    visited.add(start)
    
    # Count paths through all neighbors
    total_paths = 0
    for neighbor in graph[start]:
        total_paths += count_paths(graph, neighbor, end, visited)
    
    # Unmark for other paths
    visited.remove(start)
    
    return total_paths

def count_paths_with_required_nodes(graph, start, end, required_nodes, visited=None, visited_required=None, memo=None):
    """Count paths from start to end that visit all required nodes using memoization"""
    if visited is None:
        visited = set()
    if visited_required is None:
        visited_required = frozenset()
    if memo is None:
        memo = {}
    
    # Track which required nodes we've visited
    if start in required_nodes:
        visited_required = visited_required | {start}
    
    # Base case: reached the end
    if start == end:
        # Check if all required nodes were visited
        if all(node in visited_required for node in required_nodes):
            return 1
        return 0
    
    # No outgoing edges
    if start not in graph:
        return 0
    
    # Avoid cycles
    if start in visited:
        return 0
    
    # Check memo (state is: current node + which required nodes visited)
    state = (start, visited_required)
    if state in memo:
        return memo[state]
    
    # Mark as visited
    visited.add(start)
    
    # Count paths through all neighbors
    total_paths = 0
    for neighbor in graph[start]:
        total_paths += count_paths_with_required_nodes(graph, neighbor, end, required_nodes, visited, visited_required, memo)
    
    # Unmark for other paths
    visited.remove(start)
    
    # Cache result
    memo[state] = total_paths
    
    return total_paths

def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    graph = parse_input(content)
    
    # Part 1: Count paths from 'you' to 'out'
    num_paths_part1 = count_paths(graph, 'you', 'out')
    print(f"Part 1: {num_paths_part1}")
    
    # Part 2: Count paths from 'svr' to 'out' that visit both 'dac' and 'fft'
    num_paths_part2 = count_paths_with_required_nodes(graph, 'svr', 'out', ['dac', 'fft'])
    print(f"Part 2: {num_paths_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day11.txt")
