import io, re
s = io.open(r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html', encoding='utf-8').read()
for m in re.finditer(r'.*(TYPE5W|TYPE5T|function typedText).*', s):
    print(repr(m.group(0)))
print('--- typedText body ---')
i=s.find('function typedText')
print(s[i:i+500])
print('--- s5 markup ---')
a=s.find('id="s5"'); b=s.find('id="s6"')
print(s[a:b])
