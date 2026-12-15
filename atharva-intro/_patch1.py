import io
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()
old = '<div style="position:absolute;left:0;right:0;top:50%;transform:translateY(-50%)">'
new = '<div style="position:absolute;inset:0;display:flex;align-items:center;justify-content:center">'
print('occurrences:', s.count(old))
s = s.replace(old, new)
s = s.replace("font-size:104px;font-weight:800;\n  letter-spacing:-.05em;color:#14180F",
              "font-size:104px;font-weight:800;line-height:.95;\n  letter-spacing:-.05em;color:#14180F")
s = s.replace("font-size:118px;font-weight:800;\n  letter-spacing:-.04em;color:#FFFFFF",
              "font-size:118px;font-weight:800;line-height:.95;\n  letter-spacing:-.045em;color:#FFFFFF")
io.open(p, 'w', encoding='utf-8').write(s)
print('done')
