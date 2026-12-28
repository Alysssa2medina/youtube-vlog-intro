import sys,subprocess,os
from edl import SEG
from paths import R; n=len(SEG)
miss=[i for i in range(n) if not os.path.exists(f"{R}seg/{i:03d}.sig")]
if miss: sys.exit(f"missing {miss}")
open(R+"list.txt","w").write("".join(f"file '{R}seg/{i:03d}.mp4'\n" for i in range(n)))
with open(R+"all.f32","wb") as o:
    for i in range(n):
        d=open(f"{R}seg/{i:03d}.f32","rb").read(); want=round((SEG[i]["b"]-SEG[i]["a"])*30)*1600*8; assert len(d)==want,(i,len(d),want); o.write(d)
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",R+"list.txt","-f","f32le","-ar","48000","-ac","2","-i",R+"all.f32","-map","0:v","-map","1:a","-c:v","copy","-af","alimiter=limit=0.84:level=0:attack=3:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",R+"vlog.mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,duration,nb_frames:format=size,duration","-of","default=nw=1",R+"vlog.mp4"],capture_output=True,text=True).stdout, "expected",sum(round((s["b"]-s["a"])*30) for s in SEG))
