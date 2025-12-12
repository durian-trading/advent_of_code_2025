def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    # Split into ranges and IDs sections
    parts = content.strip().split('\n\n')
    ranges_section = parts[0].strip().split('\n')
    ids_section = parts[1].strip().split('\n')
    
    # Parse the fresh ranges
    fresh_ranges = []
    for line in ranges_section:
        if line:
            start, end = map(int, line.split('-'))
            fresh_ranges.append((start, end))
    
    # Parse the available ingredient IDs
    ingredient_ids = [int(line) for line in ids_section if line]
    
    # Part 1: Count how many IDs are fresh
    fresh_count = 0
    for ingredient_id in ingredient_ids:
        is_fresh = False
        for start, end in fresh_ranges:
            if start <= ingredient_id <= end:
                is_fresh = True
                break
        if is_fresh:
            fresh_count += 1
    
    # Part 2: Count total unique IDs covered by all ranges
    # Merge overlapping ranges first for efficiency
    sorted_ranges = sorted(fresh_ranges)
    merged_ranges = []
    
    for start, end in sorted_ranges:
        if merged_ranges and start <= merged_ranges[-1][1] + 1:
            # Overlapping or adjacent, merge
            merged_ranges[-1] = (merged_ranges[-1][0], max(merged_ranges[-1][1], end))
        else:
            # Non-overlapping, add new range
            merged_ranges.append((start, end))
    
    # Count total IDs in merged ranges
    total_fresh_ids = sum(end - start + 1 for start, end in merged_ranges)
    
    print(f"Part 1: {fresh_count}")
    print(f"Part 2: {total_fresh_ids}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day5.txt")
