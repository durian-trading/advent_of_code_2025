def solve(input_file):
    with open(input_file, 'r') as f:
        content = f.read()
    
    # Remove markdown code block markers if present
    if content.startswith('```'):
        content = content[3:]
    if content.endswith('```'):
        content = content[:-3]
    
    lines = content.strip().split('\n')
    
    # Parse red tile positions
    tiles = []
    for line in lines:
        if line:
            x, y = map(int, line.split(','))
            tiles.append((x, y))
    
    # Part 1: Find the largest rectangle using any two tiles as opposite corners
    max_area_part1 = 0
    
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            x1, y1 = tiles[i]
            x2, y2 = tiles[j]
            
            width = abs(x2 - x1) + 1
            height = abs(y2 - y1) + 1
            area = width * height
            
            max_area_part1 = max(max_area_part1, area)
    
    # Part 2: Check if rectangle is fully contained in polygon
    # Use line segment intersections instead of checking every tile
    
    def rectangle_in_polygon(min_x, max_x, min_y, max_y):
        """Check if rectangle corners are all inside or on boundary of polygon"""
        corners = [
            (min_x, min_y), (max_x, min_y),
            (max_x, max_y), (min_x, max_y)
        ]
        
        for cx, cy in corners:
            # Check if corner is on boundary
            on_boundary = False
            for i in range(len(tiles)):
                x1, y1 = tiles[i]
                x2, y2 = tiles[(i + 1) % len(tiles)]
                
                # Check if point is on this edge
                if x1 == x2 == cx and min(y1, y2) <= cy <= max(y1, y2):
                    on_boundary = True
                    break
                if y1 == y2 == cy and min(x1, x2) <= cx <= max(x1, x2):
                    on_boundary = True
                    break
            
            if not on_boundary:
                # Check if inside using ray casting
                crossings = 0
                for i in range(len(tiles)):
                    x1, y1 = tiles[i]
                    x2, y2 = tiles[(i + 1) % len(tiles)]
                    
                    if x1 == x2 and x1 > cx:  # Vertical edge to the right
                        if min(y1, y2) <= cy < max(y1, y2):
                            crossings += 1
                
                if crossings % 2 == 0:  # Outside
                    return False
        
        # All corners are inside or on boundary
        # Now check if any polygon edge crosses the rectangle interior
        for i in range(len(tiles)):
            x1, y1 = tiles[i]
            x2, y2 = tiles[(i + 1) % len(tiles)]
            
            # Check if edge crosses through rectangle
            if x1 == x2:  # Vertical edge
                if min_x < x1 < max_x:  # Edge is strictly inside rectangle horizontally
                    edge_min_y = min(y1, y2)
                    edge_max_y = max(y1, y2)
                    # Check if it crosses the rectangle vertically
                    if edge_min_y < min_y and edge_max_y > min_y:
                        return False
                    if edge_min_y < max_y and edge_max_y > max_y:
                        return False
            elif y1 == y2:  # Horizontal edge
                if min_y < y1 < max_y:  # Edge is strictly inside rectangle vertically
                    edge_min_x = min(x1, x2)
                    edge_max_x = max(x1, x2)
                    # Check if it crosses the rectangle horizontally
                    if edge_min_x < min_x and edge_max_x > min_x:
                        return False
                    if edge_min_x < max_x and edge_max_x > max_x:
                        return False
        
        return True
    
    max_area_part2 = 0
    
    for i in range(len(tiles)):
        for j in range(i + 1, len(tiles)):
            x1, y1 = tiles[i]
            x2, y2 = tiles[j]
            
            min_rx = min(x1, x2)
            max_rx = max(x1, x2)
            min_ry = min(y1, y2)
            max_ry = max(y1, y2)
            
            width = max_rx - min_rx + 1
            height = max_ry - min_ry + 1
            rect_area = width * height
            
            if rectangle_in_polygon(min_rx, max_rx, min_ry, max_ry):
                max_area_part2 = max(max_area_part2, rect_area)
    
    print(f"Part 1: {max_area_part1}")
    print(f"Part 2: {max_area_part2}")

if __name__ == "__main__":
    import sys
    solve(sys.argv[1] if len(sys.argv) > 1 else "examples/day9.txt")
