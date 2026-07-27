with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    svg = f.read()

# 1. Move the vertical line between manufacturer and QR codes
svg = svg.replace('x1="830" y1="60" x2="830" y2="200"', 'x1="760" y1="60" x2="760" y2="200"')

# 2. Add clipPath to defs
clip_path_def = """
        <linearGradient id="gradient-india" x1="0%" y1="0%" x2="100%" y2="0%">"""

clip_path_insert = """
        <clipPath id="qr-clip">
            <rect width="100" height="100" rx="12" ry="12" />
        </clipPath>
        <linearGradient id="gradient-india" x1="0%" y1="0%" x2="100%" y2="0%">"""

if '<clipPath id="qr-clip">' not in svg:
    svg = svg.replace(clip_path_def, clip_path_insert)

# 3. Update Website QR
old_website_qr = """            <g id="website_qr" transform="translate(0, 40)">
                <rect width="100" height="100" fill="#fff" stroke="#1a1a1a" stroke-width="2" rx="4" />
                {{WEBSITE_QR}}
            </g>"""

new_website_qr = """            <g id="website_qr" transform="translate(0, 40)">
                <g clip-path="url(#qr-clip)">
                    <rect width="100" height="100" fill="#fff" />
                    {{WEBSITE_QR}}
                </g>
                <rect width="100" height="100" fill="none" stroke="#1a1a1a" stroke-width="3" rx="12" />
            </g>"""

svg = svg.replace(old_website_qr, new_website_qr)

# 4. Update Instagram QR
old_insta_qr = """            <g id="instagram_qr" transform="translate(0, 40)">
                <rect width="100" height="100" fill="#fff" stroke="#ff4d6d" stroke-width="2" rx="4" />
                {{INSTAGRAM_QR}}
                <!-- Center Instagram Icon Overlay -->
                <rect x="36" y="36" width="28" height="28" rx="6" fill="#ffffff" />
                <rect x="40" y="40" width="20" height="20" rx="6" fill="none" stroke="#e1306c" stroke-width="2" />
                <circle cx="50" cy="50" r="4" fill="none" stroke="#e1306c" stroke-width="2" />
                <circle cx="55" cy="45" r="1.5" fill="#e1306c" />
            </g>"""

new_insta_qr = """            <g id="instagram_qr" transform="translate(0, 40)">
                <g clip-path="url(#qr-clip)">
                    <rect width="100" height="100" fill="#fff" />
                    {{INSTAGRAM_QR}}
                </g>
                <!-- Center Instagram Icon Overlay -->
                <rect x="36" y="36" width="28" height="28" rx="6" fill="#ffffff" />
                <rect x="40" y="40" width="20" height="20" rx="6" fill="none" stroke="#e1306c" stroke-width="2" />
                <circle cx="50" cy="50" r="4" fill="none" stroke="#e1306c" stroke-width="2" />
                <circle cx="55" cy="45" r="1.5" fill="#e1306c" />
                <rect width="100" height="100" fill="none" stroke="#ff4d6d" stroke-width="3" rx="12" />
            </g>"""

svg = svg.replace(old_insta_qr, new_insta_qr)

with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.write(svg)
