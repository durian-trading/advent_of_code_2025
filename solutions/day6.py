def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.rstrip('\n').split('\n')
    
    if not lines:
        return
    
    # Pad all lines to the same width
    max_width = max(len(line) for line in lines)
    padded = [line.ljust(max_width) for line in lines]
    
    # Identify column groups (problems) by finding contiguous non-space regions
    in_problem = False
    problem_start = None
    problems = []
    
    for col in range(max_width):
        has_content = any(padded[row][col] != ' ' for row in range(len(padded)))
        
        if has_content and not in_problem:
            problem_start = col
            in_problem = True
        elif not has_content and in_problem:
            # End of problem
            problems.append((problem_start, col - 1))
            in_problem = False
    
    if in_problem:
        problems.append((problem_start, max_width - 1))
    
    # Part 1: Calculate each problem (horizontal reading)
    grand_total_part1 = 0
    
    for start, end in problems:
        numbers = []
        operation = None
        
        # Extract numbers from all rows except the last
        for row in range(len(padded) - 1):
            num_str = padded[row][start:end+1].strip()
            if num_str:
                numbers.append(int(num_str))
        
        # Get operation from last row
        operation = padded[-1][start:end+1].strip()
        
        # Calculate result
        if numbers and operation:
            if operation == '*':
                result = 1
                for n in numbers:
                    result *= n
            else:  # operation == '+'
                result = sum(numbers)
            grand_total_part1 += result
    
    # Part 2: Calculate reading right-to-left, vertically within each problem
    grand_total_part2 = 0
    
    # Process problems from right to left
    for start, end in reversed(problems):
        numbers = []
        operation = None
        
        # Get operation from last row
        operation = padded[-1][start:end+1].strip()
        
        # Read numbers vertically column by column within this problem
        for col in range(start, end + 1):
            # Read digits vertically from top to bottom (excluding last row)
            digit_str = ''
            for row in range(len(padded) - 1):
                char = padded[row][col]
                if char.isdigit():
                    digit_str += char
            
            if digit_str:
                numbers.append(int(digit_str))
        
        # Calculate result
        if numbers and operation:
            if operation == '*':
                result = 1
                for n in numbers:
                    result *= n
            else:  # operation == '+'
                result = sum(numbers)
            grand_total_part2 += result
    
    print(f"Part 1: {grand_total_part1}")
    print(f"Part 2: {grand_total_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day6.txt")
