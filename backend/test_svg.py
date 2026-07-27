import re
with open('../svgs/logo and text.svg', 'r', encoding='utf-8') as f:
    s = f.read()

s = re.sub(r'<rect[^>]*fill="#ededed"[^>]*/>', '', s, count=1)
s = s.replace('M 0,0 c 305.33,0 610.67,0 916,0 c 0,123 0,246 0,369 c -305.33,0 -610.67,0 -916,0 c 0,-123 0,-246 0,-369 Z ', '')
s = re.sub(r'<svg([^>]*)>', r'<svg\1 viewBox="0 0 916 369">', s, count=1)
s = s.replace('width="916px"', 'width="280"').replace('height="369px"', 'height="113"')

with open('test_out.svg', 'w', encoding='utf-8') as f:
    f.write(s)
