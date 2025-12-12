import sys
import random
import time

def parse_input(input_file):
    with open(input_file, 'r') as f:
        data = f.read().strip()
    
    lines = data.split('\n')
    
    # Parse shapes
    shapes = {}
    regions = []
    
    i = 0
    while i < len(lines):
        line = lines[i].strip()
        if not line:
            i += 1
            continue
        
        # Check if this is a shape definition (format: "N:")
        if ':' in line:
            before_colon = line.split(':')[0].strip()
            after_colon = line.split(':', 1)[1].strip()
            
            # Check if it's a region line (WxH: nums)
            if 'x' in before_colon:
                width, height = map(int, before_colon.split('x'))
                quantities = list(map(int, after_colon.split()))
                regions.append((width, height, quantities))
                i += 1
            else:
                # It's a shape definition
                idx = int(before_colon)
                shape_grid = []
                i += 1
                while i < len(lines) and lines[i].strip() and ':' not in lines[i]:
                    shape_grid.append(lines[i])
                    i += 1
                shapes[idx] = shape_grid
        else:
            i += 1
    
    return shapes, regions

def get_shape_cells(shape_grid):
    """Convert shape grid to list of (row, col) offsets"""
    cells = []
    for r, row in enumerate(shape_grid):
        for c, ch in enumerate(row):
            if ch == '#':
                cells.append((r, c))
    return cells

def normalize_cells(cells):
    """Normalize cells so minimum row and col are 0"""
    if not cells:
        return tuple()
    min_r = min(r for r, c in cells)
    min_c = min(c for r, c in cells)
    normalized = tuple(sorted((r - min_r, c - min_c) for r, c in cells))
    return normalized

def get_orientations(cells):
    """Get all 8 orientations (4 rotations x 2 reflections)"""
    orientations = set()
    current = list(cells)
    for _ in range(4):
        orientations.add(normalize_cells(current))
        flipped = [(-r, c) for r, c in current]
        orientations.add(normalize_cells(flipped))
        current = [(c, -r) for r, c in current]
    return list(orientations)

def calculate_imbalances(cells):
    """
    Calculate (I_row, I_col, I_check) for a set of cells.
    I_row = Sum((-1)^r)
    I_col = Sum((-1)^c)
    I_check = Sum((-1)^(r+c))
    """
    i_row = sum(1 if r % 2 == 0 else -1 for r, c in cells)
    i_col = sum(1 if c % 2 == 0 else -1 for r, c in cells)
    i_check = sum(1 if (r + c) % 2 == 0 else -1 for r, c in cells)
    return (i_row, i_col, i_check)

def get_shape_vectors(shapes):
    """
    For each shape, return a list of possible (I_row, I_col, I_check) vectors.
    Includes all orientations and all 4 sign variations due to shifting.
    """
    shape_vectors = {}
    for idx, shape_grid in shapes.items():
        cells = get_shape_cells(shape_grid)
        orientations = get_orientations(cells)
        
        vectors = set()
        for orient_cells in orientations:
            base_vec = calculate_imbalances(orient_cells)
            # We can shift by (0,0), (0,1), (1,0), (1,1)
            # Shift (0,0): (Ir, Ic, Ich)
            vectors.add(base_vec)
            # Shift (0,1): (Ir, -Ic, -Ich)
            vectors.add((base_vec[0], -base_vec[1], -base_vec[2]))
            # Shift (1,0): (-Ir, Ic, -Ich)
            vectors.add((-base_vec[0], base_vec[1], -base_vec[2]))
            # Shift (1,1): (-Ir, -Ic, Ich)
            vectors.add((-base_vec[0], -base_vec[1], base_vec[2]))
            
        shape_vectors[idx] = list(vectors)
    return shape_vectors

def get_target_ranges(width, height, total_shape_area):
    """
    Calculate target ranges for [Sum Ir, Sum Ic, Sum Ich].
    """
    # Row Imbalance Target
    # B_row = count of even rows * width
    # W_row = count of odd rows * width
    even_rows = (height + 1) // 2
    odd_rows = height // 2
    b_row = even_rows * width
    w_row = odd_rows * width
    
    min_ir = total_shape_area - 2 * w_row
    max_ir = 2 * b_row - total_shape_area
    
    # Col Imbalance Target
    even_cols = (width + 1) // 2
    odd_cols = width // 2
    b_col = even_cols * height
    w_col = odd_cols * height
    
    min_ic = total_shape_area - 2 * w_col
    max_ic = 2 * b_col - total_shape_area
    
    # Check Imbalance Target
    # B_check = count of cells with (r+c) even
    # W_check = count of cells with (r+c) odd
    # For a rectangle WxH:
    total_cells = width * height
    b_check = (total_cells + 1) // 2
    w_check = total_cells // 2
    
    min_ich = total_shape_area - 2 * w_check
    max_ich = 2 * b_check - total_shape_area
    
    return (min_ir, max_ir), (min_ic, max_ic), (min_ich, max_ich)

def solve_subset_sum(target_ranges, items, max_iters=50000):
    """
    Try to find a selection of vectors for each item such that the sum is within ranges.
    items: list of list of vectors. items[i] is the list of allowed vectors for item i.
    """
    n = len(items)
    current_selection = [random.choice(opts) for opts in items]
    
    current_sum = [0, 0, 0]
    for vec in current_selection:
        current_sum[0] += vec[0]
        current_sum[1] += vec[1]
        current_sum[2] += vec[2]
    
    def get_error(s):
        err = 0
        for i in range(3):
            min_v, max_v = target_ranges[i]
            if s[i] < min_v:
                err += (min_v - s[i])
            elif s[i] > max_v:
                err += (s[i] - max_v)
        return err
    
    current_error = get_error(current_sum)
    if current_error == 0:
        return True
    
    # Local search
    for i in range(max_iters):
        # Pick a random item to change
        idx = random.randint(0, n - 1)
        old_vec = current_selection[idx]
        new_vec = random.choice(items[idx])
        
        if old_vec == new_vec:
            continue
            
        # Calculate new sum
        new_sum = [
            current_sum[0] - old_vec[0] + new_vec[0],
            current_sum[1] - old_vec[1] + new_vec[1],
            current_sum[2] - old_vec[2] + new_vec[2]
        ]
        
        new_error = get_error(new_sum)
        
        # Accept if better, or with small probability if worse (Simulated Annealing-ish)
        if new_error <= current_error:
            current_selection[idx] = new_vec
            current_sum = new_sum
            current_error = new_error
            if current_error == 0:
                return True
        else:
            # Simple hill climbing with restarts might be better given the landscape
            # But let's add a tiny probability of acceptance to escape local minima
            if random.random() < 0.01:
                current_selection[idx] = new_vec
                current_sum = new_sum
                current_error = new_error
    
    return False

def solve(input_file):
    shapes, regions = parse_input(input_file)
    shape_vectors = get_shape_vectors(shapes)
    
    count = 0
    for region_idx, (width, height, quantities) in enumerate(regions):
        # Prepare items list
        items = []
        total_shape_area = 0
        for shape_idx, qty in enumerate(quantities):
            if qty > 0:
                vecs = shape_vectors[shape_idx]
                items.extend([vecs] * qty)
                # Calculate area (assuming all orientations have same area, which they do)
                # Area = count of cells
                # We can get it from the first vector: Area = (Ir + 2*W_row) ? No.
                # Just get it from the shape grid
                area = len(get_shape_cells(shapes[shape_idx]))
                total_shape_area += area * qty
        
        total_area_available = width * height
        if total_shape_area > total_area_available:
            print(f"Region {region_idx}: Not enough space")
            continue
            
        target_ranges = get_target_ranges(width, height, total_shape_area)
        
        # Run solver
        # Since it's randomized, maybe run a few times if it fails?
        # But 50k iters is a lot.
        if solve_subset_sum(target_ranges, items):
            count += 1
            print(f"Region {region_idx}: Possible")
        else:
            print(f"Region {region_idx}: Impossible")
            
    print(f"Part 1: {count}")

if __name__ == "__main__":
    if len(sys.argv) < 2:
        print("Usage: python day12_fast.py <input_file>")
        sys.exit(1)
    solve(sys.argv[1])
