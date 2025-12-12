# Generic Instructions for Solving Advent of Code 2025 Days

## Workflow for Each Day

For each day `{i}` (1-25), follow these steps:

### 1. Read and Understand the Problem
- Read the problem statement from `problems/day{i}.txt`
- Extract any example input/output provided in the instructions
- Save the example input to `examples/day{i}.txt`

### 2. Write the Solution
- Create a Python solution in `solutions/day{i}.py`
- Start with a straightforward implementation
- Test against the example input first

### 3. Test the Solution
- Run the solution on the example input: `python solutions/day{i}.py examples/day{i}.txt`
- Verify that the output matches the expected result from the problem statement
- If the output is incorrect, debug and fix the solution

### 4. Optimize if Needed
- Analyze the actual input file (`inputs/day{i}.txt`) to understand its size and complexity
- If the straightforward approach is too slow, optimize the solution:
  - Look for algorithmic improvements
  - Consider using more efficient data structures
  - Identify redundant calculations
- **Important:** If a solution takes longer than 30 seconds to run, it needs optimization. Do not wait for it to complete.
- Re-test with the example to ensure correctness after optimization

### 5. Run on Actual Input
- Run the solution on the actual puzzle input: `python solutions/day{i}.py inputs/day{i}.txt`
- Report the output as the answer

## Solution Template

```python
def solve(input_file):
    with open(input_file, 'r') as f:
        data = f.read().strip()
    
    # Parse input
    lines = data.split('\n')
    
    # Part 1
    result_part1 = 0
    # ... solve part 1 ...
    
    print(f"Part 1: {result_part1}")
    
    # Part 2
    result_part2 = 0
    # ... solve part 2 ...
    
    print(f"Part 2: {result_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day1.txt")
```

## Notes

- Each day has two parts (Part 1 and Part 2)
- Always test with examples first before running on actual input
- If performance is an issue, profile the code to find bottlenecks
- Keep solutions clean and well-commented for reference
