# add the channel intro after the teaser (before segment AT)
import sys,subprocess,os
import numpy as np
from edl import SEG
from paths import R,INTRO as I; AT=4; n=637
subprocess.run(["ffmpeg","-v","error","-y","-i",I,"-an","-vf","fps=30,scale=1920:1080:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","18","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","60","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000",R+"seg/intro.mp4"],check=True)
raw=subprocess.run(["ffmpeg","-v","error","-i",I,"-vn","-af","aresample=48000,volume=8.5dB,alimiter=limit=0.84:level=0:attack=5:release=80","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); N=n*1600; a=np.vstack([a,np.zeros((max(0,N-len(a)),2),np.float32)])[:N]
f=4800; a[-f:]*=np.linspace(1,0,f,dtype=np.float32)[:,None]
k=len(SEG); names=[f"{i:03d}" for i in range(k)]; names.insert(AT,"intro")
open(R+"list2.txt","w").write("".join(f"file '{R}seg/{x}.mp4'\n" for x in names))
with open(R+"all2.f32","wb") as o:
    for x in names: o.write(a.tobytes() if x=="intro" else open(f"{R}seg/{x}.f32","rb").read())
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",R+"list2.txt","-f","f32le","-ar","48000","-ac","2","-i",R+"all2.f32","-map","0:v","-map","1:a","-c:v","copy","-af","alimiter=limit=0.84:level=0:attack=3:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",R+"vlog_i.mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=nb_frames,duration","-of","csv=p=0",R+"vlog_i.mp4"],capture_output=True,text=True).stdout,"expect",sum(round((s["b"]-s["a"])*30) for s in SEG)+n)
