import io, re
s = io.open(r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html', encoding='utf-8').read()
i=s.find('<style'); j=s.find('</style>'); css=s[i:j]
for pat in [r'#s3[^\n{]*\{[^}]*\}', r'#s3 \.ic[^\n{]*\{[^}]*\}', r'#s3 \.ring[^\n{]*\{[^}]*\}', r'#s3 \.pill[^\n{]*\{[^}]*\}', r'\.ic\{[^}]*\}', r'\.ring\{[^}]*\}', r'\.pill\{[^}]*\}']:
    print('==',pat)
    for m in re.finditer(pat, css): print(m.group(0))
print('=== s3 markup ===')
a=s.find('id="s3"'); b=s.find('id="s4"')
print(s[a:b])
