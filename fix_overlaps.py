import re

with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    svg = f.read()

# -----------------
# 1. Top Section
# -----------------
svg = svg.replace('transform="translate(100, 40)"', 'transform="translate(90, 40)"')
svg = svg.replace('x1="390" y1="60" x2="390" y2="200"', 'x1="380" y1="60" x2="380" y2="200"')
svg = svg.replace('transform="translate(420, 80)"', 'transform="translate(410, 80)"')
svg = svg.replace('x1="780" y1="60" x2="780" y2="200"', 'x1="830" y1="60" x2="830" y2="200"')
svg = svg.replace('transform="translate(820, 50)"', 'transform="translate(860, 50)"')
svg = svg.replace('x1="100" y1="220" x2="1100" y2="220"', 'x1="90" y1="220" x2="1110" y2="220"')


# -----------------
# 2. Middle Section (Features)
# -----------------
svg = svg.replace('transform="translate(110, 245)"', 'transform="translate(100, 245)"')
svg = svg.replace('transform="translate(240, 0)"', 'transform="translate(260, 0)"')
svg = svg.replace('transform="translate(480, 0)"', 'transform="translate(520, 0)"')
svg = svg.replace('transform="translate(720, 0)"', 'transform="translate(780, 0)"')
svg = svg.replace('x1="200" y1="5" x2="200" y2="55"', 'x1="230" y1="5" x2="230" y2="55"')
svg = svg.replace('x1="440" y1="5" x2="440" y2="55"', 'x1="490" y1="5" x2="490" y2="55"')
svg = svg.replace('x1="680" y1="5" x2="680" y2="55"', 'x1="750" y1="5" x2="750" y2="55"')
svg = svg.replace('x1="100" y1="320" x2="1100" y2="320"', 'x1="90" y1="320" x2="1110" y2="320"')


# -----------------
# 3. Contact Section
# -----------------
svg = svg.replace('transform="translate(110, 335)"', 'transform="translate(90, 335)"')

# Email (Starts at 0)
# Text offset: from 50 to 42
svg = svg.replace('<text x="50" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Email</text>', '<text x="42" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Email</text>')
svg = svg.replace('<text x="50" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{EMAIL}}</text>', '<text x="42" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{EMAIL}}</text>')

# Separator 1
svg = svg.replace('x1="260" y1="5" x2="260" y2="45"', 'x1="375" y1="5" x2="375" y2="45"')

# Website
svg = svg.replace('transform="translate(270, 0)"', 'transform="translate(385, 0)"')
svg = svg.replace('<text x="45" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Website</text>', '<text x="38" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Website</text>')
svg = svg.replace('<text x="45" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{WEBSITE}}</text>', '<text x="38" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{WEBSITE}}</text>')

# Separator 2
svg = svg.replace('x1="470" y1="5" x2="470" y2="45"', 'x1="645" y1="5" x2="645" y2="45"')

# Insta
svg = svg.replace('transform="translate(480, 0)"', 'transform="translate(655, 0)"')
svg = svg.replace('<text x="45" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Insta</text>', '<text x="38" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Insta</text>')
svg = svg.replace('<text x="45" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{INSTAGRAM}}</text>', '<text x="38" y="36" font-size="13" font-weight="400" fill="#4a4a4a">{{INSTAGRAM}}</text>')

# Separator 3
svg = svg.replace('x1="680" y1="5" x2="680" y2="45"', 'x1="875" y1="5" x2="875" y2="45"')

# Phone
svg = svg.replace('transform="translate(690, 0)"', 'transform="translate(885, 0)"')
svg = svg.replace('<text x="45" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Contact No.</text>', '<text x="38" y="18" font-size="16" font-weight="700" fill="#1a1a1a">Contact No.</text>')
svg = svg.replace('<text x="45" y="36" font-size="16" font-weight="600" fill="#4a4a4a">{{PHONE}}</text>', '<text x="38" y="36" font-size="16" font-weight="600" fill="#4a4a4a">{{PHONE}}</text>')

# Bottom Line
svg = svg.replace('x1="100" y1="395" x2="1100" y2="395"', 'x1="90" y1="395" x2="1110" y2="395"')


# -----------------
# 4. Pricing Table
# -----------------
# Group is at 100, 420.
# Width is 1040. So available is 1120 - 100 = 1020.
# Left padding is 100-80 = 20. Right padding is 1120-1020? Wait.
# If group is at 100, and width is 980, right edge is 1080.
# Card edge is 1120. So 20 left, 40 right.
svg = svg.replace('transform="translate(100, 420)"', 'transform="translate(90, 420)"')


with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.write(svg)
