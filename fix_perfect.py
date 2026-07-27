with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    lines = f.readlines()

for i in range(len(lines)):
    # 1. QR Codes Area
    if '<g transform="translate(860, 50)">' in lines[i]:
        lines[i] = lines[i].replace('860', '810')
        
    # 2. Contact Section Separator 1
    if 'x1="375"' in lines[i] and 'y2="45"' in lines[i]:
        lines[i] = lines[i].replace('375', '350')
        
    # Website
    if 'Website' in lines[i] and i+1 < len(lines) and '<g transform="translate(385, 0)">' in lines[i+1]:
        lines[i+1] = lines[i+1].replace('385', '350')
        
    # Separator 2
    if 'x1="645"' in lines[i] and 'y2="45"' in lines[i]:
        lines[i] = lines[i].replace('645', '590')
        
    # Insta
    if 'Insta' in lines[i] and i+1 < len(lines) and '<g transform="translate(520, 0)">' in lines[i+1]:
        lines[i+1] = lines[i+1].replace('520', '630')
        
    # Separator 3
    if 'x1="875"' in lines[i] and 'y2="45"' in lines[i]:
        lines[i] = lines[i].replace('875', '820')
        
    # Phone
    if '<g transform="translate(885, 0)">' in lines[i]:
        lines[i] = lines[i].replace('885', '850')
        
    # 3. Features Area
    # Recycled Product
    if '<g transform="translate(260, 0)">' in lines[i] and i < 110: # Around line 102
        lines[i] = lines[i].replace('260', '250')
        
    # Recycled Product vertical line
    if 'x1="490"' in lines[i] and 'y2="55"' in lines[i]:
        lines[i] = lines[i].replace('490', '500')
        
    # Eco Friendly (line 122)
    if '<g transform="translate(520, 0)">' in lines[i] and i < 130:
        lines[i] = lines[i].replace('520', '530')

with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.writelines(lines)
