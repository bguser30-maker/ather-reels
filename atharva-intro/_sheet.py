from PIL import Image
import glob, os
d = r'C:\Users\MY PC\Documents\edits\ather-reels\atharva-intro\qc'
names = ['p_004.50.png','p_007.30.png','p_009.00.png','p_015.50.png','p_017.00.png','p_019.00.png','p_021.00.png','p_023.00.png','p_025.00.png','p_027.00.png','p_029.00.png','p_031.00.png','p_032.50.png']
ims = []
for n in names:
    p = os.path.join(d,n)
    im = Image.open(p).convert('RGB')
    im.thumbnail((240,240))
    ims.append((n,im))
cols = 4
rows = (len(ims)+cols-1)//cols
W = 240*cols; H = 260*rows
sheet = Image.new('RGB',(W,H),(30,30,30))
from PIL import ImageDraw
draw = ImageDraw.Draw(sheet)
for k,(n,im) in enumerate(ims):
    r,c = divmod(k,cols)
    sheet.paste(im,(c*240, r*260+18))
    draw.text((c*240+4, r*260+2), n.replace('p_','').replace('.png',''), fill=(255,255,0))
out = os.path.join(d,'sheet_motion.png')
sheet.save(out)
print('saved', out, sheet.size)
