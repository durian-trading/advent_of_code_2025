import re
from itertools import combinations

def parse_line(line):
    """Parse a machine configuration line"""
    # Extract target state [.##.]
    target_match = re.search(r'\[([.#]+)\]', line)
    if not target_match:
        return [], [], []
    target = [1 if c == '#' else 0 for c in target_match.group(1)]
    
    # Extract buttons (0,1,2) (3,4) etc
    buttons = []
    for match in re.finditer(r'\(([0-9,]+)\)', line):
        button = [int(x) for x in match.group(1).split(',')]
        buttons.append(button)
    
    # Extract joltage requirements {3,5,4,7}
    joltage_match = re.search(r'\{([0-9,]+)\}', line)
    joltages = []
    if joltage_match:
        joltages = [int(x) for x in joltage_match.group(1).split(',')]
    
    return target, buttons, joltages

def solve_machine(target, buttons):
    """Find minimum button presses to reach target state using Gaussian elimination"""
    n_lights = len(target)
    n_buttons = len(buttons)
    
    # Try all possible combinations of buttons (brute force for small cases)
    # For each combination, we press each button 0 or 1 times
    min_presses = float('inf')
    
    # Use bitmask to try all 2^n_buttons combinations
    for mask in range(1 << n_buttons):
        state = [0] * n_lights
        presses = 0
        
        for i in range(n_buttons):
            if mask & (1 << i):
                presses += 1
                for light in buttons[i]:
                    if light < n_lights:
                        state[light] ^= 1
        
        if state == target:
            min_presses = min(min_presses, presses)
    
    return min_presses if min_presses != float('inf') else 0

def solve_joltage(joltages, buttons):
    """Find minimum button presses using integer linear programming"""
    try:
        import pulp
        
        n_counters = len(joltages)
        n_buttons = len(buttons)
        
        if n_counters == 0:
            return 0
        
        # Create the problem
        prob = pulp.LpProblem("ButtonPresses", pulp.LpMinimize)
        
        # Create variables (number of times to press each button)
        x = [pulp.LpVariable(f"button_{i}", lowBound=0, cat='Integer') for i in range(n_buttons)]
        
        # Objective: minimize total button presses
        prob += pulp.lpSum(x)
        
        # Constraints: each counter must reach its target
        for j in range(n_counters):
            constraint = pulp.lpSum(x[i] for i, button in enumerate(buttons) if j in button)
            prob += constraint == joltages[j], f"counter_{j}"
        
        # Solve
        status = prob.solve(pulp.PULP_CBC_CMD(msg=False))
        
        if status == pulp.LpStatusOptimal:
            val = pulp.value(prob.objective)
            if isinstance(val, (int, float)):
                return int(val)
        
    except (ImportError, Exception):
        pass
    
    # Fallback to greedy
    return solve_joltage_greedy(joltages, buttons)

def solve_joltage_greedy(joltages, buttons):
    """Greedy fallback"""
    n_counters = len(joltages)
    target = list(joltages)
    current = [0] * n_counters
    button_presses = [0] * len(buttons)
    
    max_iterations = sum(joltages) + 100
    iteration = 0
    
    while current != target and iteration < max_iterations:
        iteration += 1
        
        # Find button with best efficiency
        best_button = -1
        best_score = -float('inf')
        
        for btn_idx, button in enumerate(buttons):
            # Score based on how much needed deficit this covers
            score = 0
            for counter_idx in button:
                if counter_idx < n_counters:
                    deficit = target[counter_idx] - current[counter_idx]
                    if deficit > 0:
                        score += min(deficit, 1)
                    elif deficit < 0:
                        score -= 100  # Heavy penalty
            
            if score > best_score:
                best_score = score
                best_button = btn_idx
        
        if best_button == -1 or best_score <= 0:
            break
        
        # Press the best button
        button_presses[best_button] += 1
        for counter_idx in buttons[best_button]:
            if counter_idx < n_counters:
                current[counter_idx] += 1
    
    if current == target:
        return sum(button_presses)
    return 0

def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    
    total_presses_part1 = 0
    total_presses_part2 = 0
    
    for line in lines:
        if line.strip():
            target, buttons, joltages = parse_line(line)
            min_presses = solve_machine(target, buttons)
            total_presses_part1 += min_presses
            
            if joltages:
                min_presses_joltage = solve_joltage(joltages, buttons)
                total_presses_part2 += min_presses_joltage
    
    print(f"Part 1: {total_presses_part1}")
    print(f"Part 2: {total_presses_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day10.txt")
