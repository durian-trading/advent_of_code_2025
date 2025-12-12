def find_max_joltage(bank):
    """Find the maximum 2-digit number from two digits in a bank"""
    max_joltage = 0
    
    # Try all pairs of indices where i < j
    for i in range(len(bank)):
        for j in range(i + 1, len(bank)):
            # Form a 2-digit number from bank[i] and bank[j]
            joltage = int(bank[i] + bank[j])
            max_joltage = max(max_joltage, joltage)
    
    return max_joltage

def find_max_joltage_part2(bank):
    """Find the maximum 12-digit number from exactly 12 digits in a bank using greedy approach"""
    n = len(bank)
    num_to_select = 12
    
    if n < num_to_select:
        return 0
    
    # Greedy approach: at each step, pick the largest digit that still leaves enough digits
    selected_indices = []
    start_pos = 0
    
    for step in range(num_to_select):
        # How many more digits do we need after this one?
        remaining_to_select = num_to_select - step - 1
        # How many positions are left in the bank after we pick the next digit?
        positions_left = n - start_pos - 1
        
        # We can look ahead at most (positions_left - remaining_to_select) positions
        max_look_ahead = positions_left - remaining_to_select
        
        # Find the largest digit in the range we can look at
        max_digit = -1
        max_pos = start_pos
        for pos in range(start_pos, start_pos + max_look_ahead + 1):
            if int(bank[pos]) > max_digit:
                max_digit = int(bank[pos])
                max_pos = pos
        
        selected_indices.append(max_pos)
        start_pos = max_pos + 1
    
    joltage_str = ''.join(bank[i] for i in selected_indices)
    return int(joltage_str)

def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    
    total_part1 = 0
    total_part2 = 0
    
    for bank in lines:
        if bank:  # Skip empty lines
            max_jolt1 = find_max_joltage(bank)
            max_jolt2 = find_max_joltage_part2(bank)
            total_part1 += max_jolt1
            total_part2 += max_jolt2
    
    print(f"Part 1: {total_part1}")
    print(f"Part 2: {total_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day3.txt")
