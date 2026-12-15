import io, re, subprocess, sys, tempfile, os
p = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\index.html'
s = io.open(p, encoding='utf-8').read()
scripts = re.findall(r'<script[^>]*>(.*?)</script>', s, re.S)
js = '\n'.join(scripts)
fd, tmp = tempfile.mkstemp(suffix='.js'); os.close(fd)
io.open(tmp,'w',encoding='utf-8').write(js)
r = subprocess.run(['node','--check',tmp], capture_output=True, text=True)
print('node --check rc', r.returncode)
print(r.stdout); print(r.stderr)
os.remove(tmp)
