def is_invalid_id_part1(num):
    """Check if a number is an invalid ID (digit sequence repeated exactly twice)"""
    s = str(num)
    length = len(s)
    
    # Length must be even
    if length % 2 != 0:
        return False
    
    # Check if the first half equals the second half
    mid = length // 2
    return s[:mid] == s[mid:]

def is_invalid_id_part2(num):
    """Check if a number is an invalid ID (digit sequence repeated at least twice)"""
    s = str(num)
    length = len(s)
    
    # Try all possible pattern lengths (from 1 to length//2)
    for pattern_len in range(1, length // 2 + 1):
        if length % pattern_len == 0:  # Must divide evenly
            pattern = s[:pattern_len]
            # Check if the entire string is made of this pattern repeated
            if pattern * (length // pattern_len) == s:
                return True
    
    return False

def solve(input_file):
    with open(input_file, 'r') as f:
        data = f.read().strip()
    
    # Parse the ranges
    ranges = data.split(',')
    
    total_part1 = 0
    total_part2 = 0
    
    for range_str in ranges:
        if not range_str:
            continue
        
        start, end = map(int, range_str.split('-'))
        
        # Check all numbers in the range
        for num in range(start, end + 1):
            if is_invalid_id_part1(num):
                total_part1 += num
            if is_invalid_id_part2(num):
                total_part2 += num
    
    print(f"Part 1: {total_part1}")
    print(f"Part 2: {total_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day2.txt")
