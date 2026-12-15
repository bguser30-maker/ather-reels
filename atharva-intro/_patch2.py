import io
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()
pairs = [
    ('#s8 .tail{position:absolute;left:0;right:0;text-align:center;top:1000px',
     '#s8 .tail{position:absolute;left:0;right:0;text-align:center;top:1022px'),
    ('id="l8a" style="top:210px"', 'id="l8a" style="top:166px"'),
    ('id="l8b" style="top:300px;font-size:92px;opacity:0"',
     'id="l8b" style="top:258px;font-size:84px;opacity:0"'),
]
for a, b in pairs:
    n = s.count(a)
    print(n, a[:50])
    s = s.replace(a, b)
io.open(p, 'w', encoding='utf-8').write(s)
print('written')
