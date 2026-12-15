import io, re
s = io.open(r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html', encoding='utf-8').read()
for m in re.finditer(r'.*nm[12].*', s):
    print(repr(m.group(0)))
print('---- .nm css ----')
for m in re.finditer(r'#s2[^\n{]*\.nm[^\n{]*\{[^}]*\}', s):
    print(m.group(0))
print('---- filter on nm? ----')
print('nm1 filter refs:', s.count("$('nm1')"))
