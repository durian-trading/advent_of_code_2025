def count_accessible(grid):
    """Count and return positions of rolls with fewer than 4 adjacent rolls"""
    rows = len(grid)
    cols = len(grid[0]) if rows > 0 else 0
    directions = [(-1, -1), (-1, 0), (-1, 1), (0, -1), (0, 1), (1, -1), (1, 0), (1, 1)]
    
    accessible = []
    
    for i in range(rows):
        for j in range(cols):
            if grid[i][j] == '@':
                adjacent_rolls = 0
                for di, dj in directions:
                    ni, nj = i + di, j + dj
                    if 0 <= ni < rows and 0 <= nj < cols and grid[ni][nj] == '@':
                        adjacent_rolls += 1
                
                if adjacent_rolls < 4:
                    accessible.append((i, j))
    
    return accessible

def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    grid = [list(line) for line in lines if line]
    
    # Part 1: Count initially accessible rolls
    accessible = count_accessible(grid)
    part1_count = len(accessible)
    
    # Part 2: Keep removing accessible rolls until none remain
    total_removed = 0
    while True:
        accessible = count_accessible(grid)
        if not accessible:
            break
        
        # Remove all accessible rolls
        for i, j in accessible:
            grid[i][j] = '.'
        
        total_removed += len(accessible)
    
    print(f"Part 1: {part1_count}")
    print(f"Part 2: {total_removed}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day4.txt")
