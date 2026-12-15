import io, re
s = io.open(r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html', encoding='utf-8').read()
ids = re.findall(r'id="([^"]+)"', s)
print('ALL IDS:')
print(ids)
