import re

with open('templates/back_template.svg', 'r', encoding='utf-8') as f:
    svg = f.read()

# 1. Reduce width of the main rect
svg = svg.replace('width="1120"', 'width="1040"')
svg = svg.replace('x="40" y="30"', 'x="80" y="30"')

# 2. Increase font sizes
svg = svg.replace('font-size="11"', 'font-size="13"')
svg = svg.replace('font-size="12"', 'font-size="14"')
svg = svg.replace('font-size="14"', 'font-size="16"')
svg = svg.replace('font-size="16"', 'font-size="18"')
svg = svg.replace('font-size="22"', 'font-size="24"')

# 3. Shift elements to fit the new 1040 width (80 to 1120)
svg = svg.replace('transform="translate(80, 40)"', 'transform="translate(100, 40)"')
svg = svg.replace('x1="840" y1="60" x2="840" y2="200"', 'x1="780" y1="60" x2="780" y2="200"')
svg = svg.replace('transform="translate(880, 50)"', 'transform="translate(820, 50)"')
svg = svg.replace('x1="70" y1="220" x2="1130" y2="220"', 'x1="100" y1="220" x2="1100" y2="220"')

svg = svg.replace('transform="translate(90, 245)"', 'transform="translate(110, 245)"')
svg = svg.replace('transform="translate(260, 0)"', 'transform="translate(240, 0)"')
svg = svg.replace('transform="translate(530, 0)"', 'transform="translate(480, 0)"')
svg = svg.replace('transform="translate(800, 0)"', 'transform="translate(720, 0)"')
svg = svg.replace('x1="225" y1="5" x2="225" y2="55"', 'x1="200" y1="5" x2="200" y2="55"')
svg = svg.replace('x1="495" y1="5" x2="495" y2="55"', 'x1="440" y1="5" x2="440" y2="55"')
svg = svg.replace('x1="765" y1="5" x2="765" y2="55"', 'x1="680" y1="5" x2="680" y2="55"')
svg = svg.replace('x1="70" y1="320" x2="1130" y2="320"', 'x1="100" y1="320" x2="1100" y2="320"')

svg = svg.replace('transform="translate(70, 335)"', 'transform="translate(110, 335)"')
svg = svg.replace('x1="280" y1="5" x2="280" y2="45"', 'x1="260" y1="5" x2="260" y2="45"')
svg = svg.replace('transform="translate(290, 0)"', 'transform="translate(270, 0)"')
svg = svg.replace('x1="510" y1="5" x2="510" y2="45"', 'x1="470" y1="5" x2="470" y2="45"')
svg = svg.replace('transform="translate(520, 0)"', 'transform="translate(480, 0)"')
svg = svg.replace('x1="740" y1="5" x2="740" y2="45"', 'x1="680" y1="5" x2="680" y2="45"')
svg = svg.replace('transform="translate(750, 0)"', 'transform="translate(690, 0)"')
svg = svg.replace('x1="70" y1="395" x2="1130" y2="395"', 'x1="100" y1="395" x2="1100" y2="395"')

svg = svg.replace('transform="translate(70, 420)"', 'transform="translate(100, 420)"')
svg = svg.replace('x1="280" y1="5" x2="280" y2="120"', 'x1="260" y1="5" x2="260" y2="120"')
svg = svg.replace('x1="440" y1="5" x2="440" y2="120"', 'x1="410" y1="5" x2="410" y2="120"')
svg = svg.replace('x1="600" y1="5" x2="600" y2="120"', 'x1="560" y1="5" x2="560" y2="120"')
svg = svg.replace('x1="760" y1="5" x2="760" y2="120"', 'x1="710" y1="5" x2="710" y2="120"')
svg = svg.replace('x1="920" y1="5" x2="920" y2="120"', 'x1="860" y1="5" x2="860" y2="120"')
svg = svg.replace('x1="240" y1="58" x2="1050" y2="58"', 'x1="220" y1="58" x2="980" y2="58"')
svg = svg.replace('x="360" y="30"', 'x="335" y="30"')
svg = svg.replace('x="360" y="98"', 'x="335" y="98"')
svg = svg.replace('x="520" y="30"', 'x="485" y="30"')
svg = svg.replace('x="520" y="98"', 'x="485" y="98"')
svg = svg.replace('x="680" y="30"', 'x="635" y="30"')
svg = svg.replace('x="680" y="98"', 'x="635" y="98"')
svg = svg.replace('x="840" y="30"', 'x="785" y="30"')
svg = svg.replace('x="840" y="98"', 'x="785" y="98"')
svg = svg.replace('x="1000" y="30"', 'x="935" y="30"')
svg = svg.replace('x="1000" y="98"', 'x="935" y="98"')


with open('templates/back_template.svg', 'w', encoding='utf-8') as f:
    f.write(svg)
