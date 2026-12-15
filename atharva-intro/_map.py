import re
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = open(p, encoding='utf-8').read()
lines = s.splitlines()
print(len(lines), 'lines')
for i, l in enumerate(lines, 1):
    if re.search(r'<!--\s*=*\s*S\d|id="s\d|SCENE S\d', l):
        print(i, l.strip()[:150])
