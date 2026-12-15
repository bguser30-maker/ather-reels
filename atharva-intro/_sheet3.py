from PIL import Image, ImageDraw
import os
d = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\qc'
times = ['1.90','2.70','3.20','3.75','4.80','5.10','5.40','6.10','6.45','7.90','8.20','9.10']
labels = ['1.90 flood','2.70 type','3.20 type','3.75 name','4.80 orbit','5.10 orbit','5.40 orbit','6.10 count','6.45 count','7.90 type-pan','8.20 type-pan','9.10 blue']
ims=[]
for t,lb in zip(times,labels):
    n='ex_'+t.replace('.','')+'.png'
    im=Image.open(os.path.join(d,n)).convert('RGB'); im.thumbnail((240,240)); ims.append((lb,im))
cols=4; rows=(len(ims)+cols-1)//cols
sheet=Image.new('RGB',(240*cols,260*rows),(20,20,20)); dr=ImageDraw.Draw(sheet)
for k,(lb,im) in enumerate(ims):
    r,c=divmod(k,cols); sheet.paste(im,(c*240,r*260+18)); dr.text((c*240+4,r*260+2),lb,fill=(255,255,0))
out=os.path.join(d,'sheet_export.png'); sheet.save(out); print('saved',out,sheet.size)
