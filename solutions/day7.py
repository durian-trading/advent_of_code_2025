def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    grid = [list(line) for line in lines]
    
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    
    # Find starting position 'S'
    start_row, start_col = 0, 0
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == 'S':
                start_row, start_col = i, j
                break
    
    # Part 1: Count unique splitters activated
    from collections import deque
    beams = deque([(start_row + 1, start_col)])
    activated_splitters = set()
    processed = set()
    
    while beams:
        row, col = beams.popleft()
        
        if (row, col) in processed:
            continue
        processed.add((row, col))
        
        while row < rows:
            if grid[row][col] == '^':
                if (row, col) not in activated_splitters:
                    activated_splitters.add((row, col))
                
                next_row = row + 1
                
                if col - 1 >= 0 and next_row < rows:
                    beams.append((next_row, col - 1))
                
                if col + 1 < cols and next_row < rows:
                    beams.append((next_row, col + 1))
                
                break
            
            row += 1
    
    # Part 2: Count unique timelines (paths)
    # A timeline is uniquely identified by the sequence of final positions
    # We need to track all possible paths
    
    def count_timelines(row, col, memo):
        """Count how many timelines originate from this position"""
        if row >= rows:
            # Exited the manifold - this is 1 timeline
            return 1
        
        if (row, col) in memo:
            return memo[(row, col)]
        
        # Move down until we hit a splitter or exit
        current_row = row
        while current_row < rows:
            if grid[current_row][col] == '^':
                # Hit a splitter - split into two timelines
                next_row = current_row + 1
                left_timelines = 0
                right_timelines = 0
                
                if col - 1 >= 0:
                    left_timelines = count_timelines(next_row, col - 1, memo)
                
                if col + 1 < cols:
                    right_timelines = count_timelines(next_row, col + 1, memo)
                
                result = left_timelines + right_timelines
                memo[(row, col)] = result
                return result
            
            current_row += 1
        
        # Exited the manifold
        memo[(row, col)] = 1
        return 1
    
    memo = {}
    total_timelines = count_timelines(start_row + 1, start_col, memo)
    
    print(f"Part 1: {len(activated_splitters)}")
    print(f"Part 2: {total_timelines}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day7.txt")
