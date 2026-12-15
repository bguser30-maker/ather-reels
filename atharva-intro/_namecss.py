import io, re
s = io.open(r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html', encoding='utf-8').read()
i = s.find('<style')
j = s.find('</style>')
css = s[i:j]
for m in re.finditer(r'[^\n]*\.name[^\n]*', css):
    print(m.group(0))
print('=== s2 css ===')
for m in re.finditer(r'#s2[^\n{]*\{[^}]*\}', css):
    print(m.group(0))
print('=== .txt ===')
for m in re.finditer(r'\.txt[^\n{]*\{[^}]*\}', css):
    print(m.group(0))
