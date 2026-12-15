import io, re
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()
print('cam wrappers:', re.findall(r'id="c\d"', s))
print('rf1:', 'id="rf1"' in s)
print('orbit3:', 'id="orbit3"' in s)
print('bloom4:', 'id="bloom4"' in s)
print('s1 row1 centre:', 'justify-content:center}\n' in s and '#s1 .row1{position:absolute;left:0;right:0;top:470px' in s)
print('s2 dark text:', 'color:#2A0B0B' in s)
# balance check
print('div open:', s.count('<div'), 'div close:', s.count('</div>'))
