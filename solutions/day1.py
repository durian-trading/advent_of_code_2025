def solve(input_file):
    with open(input_file, 'r') as f:
        data = f.read().strip()
    
    # Parse input
    lines = data.split('\n')
    
    # The dial starts at 50
    position = 50
    count_part1 = 0
    count_part2 = 0
    
    for line in lines:
        if not line:  # Skip empty lines
            continue
        direction = line[0]  # 'L' or 'R'
        distance = int(line[1:])
        
        # For part 2, count every time we pass through 0 during the rotation
        if direction == 'L':
            # Count zeros passed when rotating left
            for _ in range(distance):
                position -= 1
                if position < 0:
                    position += 100
                if position == 0:
                    count_part2 += 1
        else:  # direction == 'R'
            # Count zeros passed when rotating right
            for _ in range(distance):
                position += 1
                if position >= 100:
                    position -= 100
                if position == 0:
                    count_part2 += 1
        
        # For part 1, just count if we land on 0
        if position == 0:
            count_part1 += 1
    
    print(f"Part 1: {count_part1}")
    print(f"Part 2: {count_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day1.txt")
