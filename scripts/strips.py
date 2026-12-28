import sys
from PIL import Image,ImageDraw
import os
names=sys.argv[2:]; ims=[]
for n in names:
    im=Image.open(f"strip/{n}.jpg").convert("RGB"); 
    if im.width>1700: im=im.resize((1700,int(im.height*1700/im.width)))
    c=Image.new("RGB",(1700,im.height+20)); c.paste(im,(0,20)); ImageDraw.Draw(c).text((4,3),n,fill="yellow"); ims.append(c)
H=sum(i.height for i in ims); o=Image.new("RGB",(1700,H)); y=0
for i in ims: o.paste(i,(0,y)); y+=i.height
o.save(sys.argv[1],quality=80)
