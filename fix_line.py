with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    svg = f.read()

# The vertical line between manufacturer and QR codes is currently at 760.
# Let's move it to 780 to give more breathing room to the long company name.
svg = svg.replace('x1="760" y1="60" x2="760" y2="200"', 'x1="780" y1="60" x2="780" y2="200"')

with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.write(svg)
