import re

with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    svg = f.read()

# Currently MANUFACTURED BY is 18 (originally 12, user wants 14)
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">MANUFACTURED BY', 'font-size="14" font-weight="700" fill="#1a1a1a">MANUFACTURED BY')

# Company Name is 24 (originally 22, user wants 24) -> Leave it at 24

# Address lines are 18 (originally 14, user wants 16)
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">{{ADDRESS_LINE_1', 'font-size="16" font-weight="400" fill="#4a4a4a">{{ADDRESS_LINE_1')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">{{ADDRESS_LINE_2', 'font-size="16" font-weight="400" fill="#4a4a4a">{{ADDRESS_LINE_2')

# Tagline is 18 (originally 14, user wants 16)
svg = svg.replace('font-size="18" font-weight="600" fill="#1a1a1a">{{TAGLINE}}', 'font-size="16" font-weight="600" fill="#1a1a1a">{{TAGLINE}}')

# QR Codes
# SCAN TO VISIT was 11, became 13, user wants 13 -> Leave it

# Features
# Headers were 14, became 18! User wants 16.
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">BRIGHT PAPER', 'font-size="16" font-weight="700" fill="#1a1a1a">BRIGHT PAPER')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">RECYCLED PRODUCT', 'font-size="16" font-weight="700" fill="#1a1a1a">RECYCLED PRODUCT')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">ECO FRIENDLY', 'font-size="16" font-weight="700" fill="#1a1a1a">ECO FRIENDLY')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">PEOPLE FRIENDLY', 'font-size="16" font-weight="700" fill="#1a1a1a">PEOPLE FRIENDLY')

# Feature subtext was 12, became 18! User wants 14.
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Better Writing', 'font-size="14" font-weight="400" fill="#4a4a4a">Better Writing')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Experience', 'font-size="14" font-weight="400" fill="#4a4a4a">Experience')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Made with', 'font-size="14" font-weight="400" fill="#4a4a4a">Made with')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Responsibility', 'font-size="14" font-weight="400" fill="#4a4a4a">Responsibility')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Better for Nature', 'font-size="14" font-weight="400" fill="#4a4a4a">Better for Nature')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Better for Future', 'font-size="14" font-weight="400" fill="#4a4a4a">Better for Future')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">Quality that Cares', 'font-size="14" font-weight="400" fill="#4a4a4a">Quality that Cares')
svg = svg.replace('font-size="18" font-weight="400" fill="#4a4a4a">for You', 'font-size="14" font-weight="400" fill="#4a4a4a">for You')

# Contact section
# Headers were 14, became 18. User wants 16.
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">Email', 'font-size="16" font-weight="700" fill="#1a1a1a">Email')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">Website', 'font-size="16" font-weight="700" fill="#1a1a1a">Website')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">Insta', 'font-size="16" font-weight="700" fill="#1a1a1a">Insta')
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a">Contact No.', 'font-size="16" font-weight="700" fill="#1a1a1a">Contact No.')

# Values were 11, became 13.
# Phone was 14, became 18!
svg = svg.replace('font-size="18" font-weight="600" fill="#4a4a4a">{{PHONE}}', 'font-size="16" font-weight="600" fill="#4a4a4a">{{PHONE}}')

# Pricing table headers were 16, became 18!
svg = svg.replace('font-size="18" font-weight="700" fill="#ffffff"', 'font-size="18" font-weight="700" fill="#ffffff"') # Wait, maybe leave them at 18? Actually user wanted them slightly bigger, so 18 is fine.

# Pricing columns were 16, became 18
svg = svg.replace('font-size="18" font-weight="700" fill="#1a1a1a" text-anchor="middle">{{PAGE', 'font-size="18" font-weight="700" fill="#1a1a1a" text-anchor="middle">{{PAGE')


with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.write(svg)
