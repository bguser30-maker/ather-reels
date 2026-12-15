from PIL import Image, ImageDraw
import os
d = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\qc'
names = ['p_007.28.png','p_026.30.png','p_027.40.png','p_028.30.png','p_030.50.png','p_031.40.png','p_032.00.png']
cols=4
ims=[]
for n in names:
    im=Image.open(os.path.join(d,n)).convert('RGB'); im.thumbnail((240,240)); ims.append((n,im))
rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(240*cols,260*rows),(30,30,30)); dr=ImageDraw.Draw(sheet)
for k,(n,im) in enumerate(ims):
    r,c=divmod(k,cols); sheet.paste(im,(c*240,r*260+18)); dr.text((c*240+4,r*260+2),n.replace('p_','').replace('.png',''),fill=(255,255,0))
out=os.path.join(d,'sheet2.png'); sheet.save(out); print('saved',out,sheet.size)
