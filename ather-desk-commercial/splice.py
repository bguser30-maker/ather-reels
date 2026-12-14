import io,re
p=r"C:\Users\MY PC\Documents\edits\ather-reels\ather-desk-commercial\index.html"
s=open(p,encoding="utf-8").read()
new=open(r"C:\Users\MY PC\Documents\edits\ather-reels\ather-desk-commercial\_new_seek.js",encoding="utf-8").read()
i=s.index("function seek(T){")
j=s.index("window.__seek=seek;")
s2=s[:i]+new+"\n"+s[j:]
open(p,"w",encoding="utf-8").write(s2)
print("spliced", len(s),"->",len(s2))
