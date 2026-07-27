"""
Extract the lotus flower paths from 'logo and text.svg' and create a standalone logo SVG.
The flower is located in the left portion of the original SVG (roughly x: 20-280, y: 40-300).
We identify flower paths by their fill colors (purples, pinks, corals).
"""
import re

# Read the source SVG
with open(r"e:\Python trash\Deepu website\App\svgs\logo and text.svg", 'r') as f:
    content = f.read()

# Extract all <g><path .../></g> elements
pattern = r'<g><path\s+fill="([^"]+)"(?:\s+stroke="[^"]*")?(?:\s+stroke-width="[^"]*")?\s+d="([^"]+)"\s*/></g>'
matches = re.findall(pattern, content)

# Flower colors (purples, pinks, corals, magentas) - exclude grays, blacks, whites, browns
flower_colors = set()
non_flower_prefixes = ['#ed', '#0', '#1', '#d4', '#d2', '#e1', '#eb', '#ee', '#bf', '#a6', '#8b', '#6d', '#4f',
                        '#87', '#e8d', '#db', '#a9', '#88', '#c5', '#73', '#07']

for fill, path_d in matches:
    # Check if this path could be part of the flower
    # Flower is in the left portion, so check if path coordinates are in the right range
    # Extract first M coordinate
    m_match = re.search(r'M\s+([\d.]+),([\d.]+)', path_d)
    if m_match:
        x, y = float(m_match.group(1)), float(m_match.group(2))
        
        # Flower area: roughly x: 50-280, y: 40-300
        is_flower_area = 50 <= x <= 280 and 30 <= y <= 300
        
        # Check color - flower uses purples, pinks, corals
        is_flower_color = fill.startswith('#') and not any(fill.lower().startswith(p) for p in ['#ed', '#07', '#0d', '#0e', '#d4', '#d2', '#e1e1', '#eb', '#ee', '#bf', '#a6', '#8b', '#6d', '#4f4', '#87', '#e8d', '#dbc', '#a98', '#886', '#c5a', '#736'])
        
        if is_flower_area and is_flower_color:
            flower_colors.add(fill)
            print(f"FLOWER: fill={fill}, start=({x},{y}), path_len={len(path_d)}")
        else:
            if x < 280:
                print(f"SKIP:   fill={fill}, start=({x},{y}), area={is_flower_area}, color={is_flower_color}")

print(f"\nFlower colors found: {sorted(flower_colors)}")

# Now extract flower paths and compute bounding box
flower_paths = []
all_coords = []

for fill, path_d in matches:
    m_match = re.search(r'M\s+([\d.]+),([\d.]+)', path_d)
    if m_match:
        x, y = float(m_match.group(1)), float(m_match.group(2))
        is_flower_area = 50 <= x <= 280 and 30 <= y <= 300
        is_flower_color = fill.startswith('#') and not any(fill.lower().startswith(p) for p in ['#ed', '#07', '#0d', '#0e', '#d4', '#d2', '#e1e1', '#eb', '#ee', '#bf', '#a6', '#8b', '#6d', '#4f4', '#87', '#e8d', '#dbc', '#a98', '#886', '#c5a', '#736'])
        
        if is_flower_area and is_flower_color:
            flower_paths.append((fill, path_d))
            # Extract all numeric coordinates for bounding box
            coords = re.findall(r'([\d.]+),([\d.]+)', path_d)
            for cx, cy in coords:
                all_coords.append((float(cx), float(cy)))

if all_coords:
    min_x = min(c[0] for c in all_coords) - 5
    min_y = min(c[1] for c in all_coords) - 5
    max_x = max(c[0] for c in all_coords) + 5
    max_y = max(c[1] for c in all_coords) + 5
    
    width = max_x - min_x
    height = max_y - min_y
    
    print(f"\nBounding box: ({min_x},{min_y}) to ({max_x},{max_y})")
    print(f"Size: {width} x {height}")
    print(f"Number of flower paths: {len(flower_paths)}")

    # Build the standalone SVG
    # We'll translate all paths so the flower starts near (0,0)
    svg_lines = []
    svg_lines.append(f'<svg xmlns="http://www.w3.org/2000/svg" viewBox="{min_x} {min_y} {width} {height}" width="{int(width)}" height="{int(height)}">')
    
    for fill, path_d in flower_paths:
        stroke = f' stroke="{fill}" stroke-width="0.5"'
        svg_lines.append(f'  <g><path fill="{fill}"{stroke} d="{path_d}"/></g>')
    
    svg_lines.append('</svg>')
    
    output_path = r"e:\Python trash\Deepu website\App\logo.svg"
    with open(output_path, 'w') as f:
        f.write('\n'.join(svg_lines))
    
    print(f"\nSaved flower logo to: {output_path}")
else:
    print("No flower paths found!")
