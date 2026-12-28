import sys,subprocess,os
from edl import SEG
from PIL import Image,ImageDraw; from concurrent.futures import ThreadPoolExecutor as T
a,b,o=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3]; J=[]
for i in range(a,b):
    d=SEG[i]["b"]-SEG[i]["a"]; k=max(1,min(4,round(d/3.2)))
    J+=[(i,d*(j+.5)/k) for j in range(k)]
def f(x):
    r=subprocess.run(["ffmpeg","-v","error","-threads","1","-ss",f"{x[1]:.2f}","-i",f"seg/{x[0]:03d}.mp4","-frames:v","1","-vf","scale=400:225","-f","rawvideo","-pix_fmt","rgb24","-"],capture_output=True).stdout
    im=Image.frombytes("RGB",(400,225),r); ImageDraw.Draw(im).text((370,2),str(x[0]),fill="yellow"); return im
L=list(T(2).map(f,J)); c=5; S=Image.new("RGB",(400*c,225*((len(L)+c-1)//c)))
for n,im in enumerate(L): S.paste(im,(n%c*400,n//c*225))
S.save(o,quality=85); print(len(L))
