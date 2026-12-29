# joins the segments, lays the carols underneath, adds the channel intro. -> $NS_WORK/vlog.mp4
import os,sys,subprocess,wave,numpy as np
from render import B,O; from edl import SEG,INTRO_AT
INTRO=sys.argv[1]; IN=637; SR=48000
NAT=os.environ.get("NATURAL")=="1"; OUT=B+("vlog_natural" if NAT else "vlog"); LIST=OUT+".txt"   # NATURAL=1: only the real sound, no carols
miss=[i for i in range(len(SEG)) if not os.path.exists(f"{O}{i:03d}.sig") or open(f"{O}{i:03d}.sig").read()!=repr(SEG[i])]
if miss: sys.exit(f"missing {miss}")
enc=["-c:v","libx264","-preset","veryfast","-crf","18","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","60","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000"]
if not os.path.exists(O+"intro.mp4"): subprocess.run(["ffmpeg","-v","error","-y","-i",INTRO,"-an","-vf","fps=30,scale=1920:1080:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1,format=yuv420p","-frames:v",str(IN),*enc,O+"intro.mp4"],check=True)
raw=subprocess.run(["ffmpeg","-v","error","-i",INTRO,"-vn","-af","aresample=48000,volume=8.5dB,alimiter=limit=0.84:level=0:attack=5:release=80","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
ia=np.zeros((IN*1600,2),np.float32); x=np.frombuffer(raw,np.float32).reshape(-1,2)[:len(ia)]; ia[:len(x)]=x; ia[-4800:]*=np.linspace(1,0,4800,dtype=np.float32)[:,None]
def load(m):
    w=wave.open(f"{B}mus/{m}.wav"); a=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    e=np.where(abs(a).max(1)>.002)[0][-1]; return a[:e]
LV=dict(silent=5.5,deck=0,jingle=1.5,bells=-1)
def bed(ix):
    n=sum(SEG[i]["n"] for i in ix)*1600; out=np.zeros((n,2),np.float32); g=np.zeros(n,np.float32); ch=[]; p=0
    for i in ix:
        if "mu" in SEG[i]: ch.append((p,SEG[i]["mu"]))
        s=SEG[i]; m=s["n"]*1600; lv=-13 if s.get("say") else -5 if s.get("loud") else 2
        g[p:p+m]=10**(lv/20); p+=m
    ch.append((n,None))
    for (a,m),(b,_) in zip(ch,ch[1:]):
        if not m: continue
        w=load(m); L=b-a+(24000 if b<n else 0); L=min(L,n-a); t=np.tile(w,(L//len(w)+1,1))[:L]*10**(LV[m]/20); f=24000; t=t.copy()
        t[:4800]*=np.linspace(0,1,4800)[:,None]; t[-f:]*=np.linspace(1,0,f)[:,None]; out[a:a+L]+=t
    k=9600; c=np.cumsum(np.pad(g,(k,k),mode="edge"),dtype=np.float64); g=((c[2*k:]-c[:-2*k])/(2*k))[:n].astype(np.float32)
    return out*g[:,None]
def lift(i): return 10**(5/20) if not SEG[i].get("say") and not SEG[i].get("loud") else 1   # quiet rooms a little louder without music
def real(i):   # a photo, card or clip with no recorded sound borrows the living-room sound of piece 49
    x=np.fromfile(f"{O}{i:03d}.f32",np.float32).reshape(-1,2)
    if np.sqrt((x**2).mean())<1e-3:
        r=np.fromfile(f"{O}049.f32",np.float32).reshape(-1,2)[4800:-4800]; r=np.vstack([r,r[::-1]]); r=np.tile(r,(len(x)//len(r)+1,1))[:len(x)].copy()
        w=np.linspace(0,1,4800,dtype=np.float32)[:,None]; r[:4800]*=w; r[-4800:]*=w[::-1]; return np.tanh(r*10**(3/20))
    return np.tanh(x*lift(i))
def part(ix):
    if NAT: return np.vstack([real(i) for i in ix])
    return np.vstack([np.fromfile(f"{O}{i:03d}.f32",np.float32).reshape(-1,2) for i in ix])+bed(ix)
k=len(SEG); a=np.vstack([part(range(INTRO_AT)),ia,part(range(INTRO_AT,k))]); a[-SR:]*=np.linspace(1,0,SR,dtype=np.float32)[:,None]; a.astype(np.float32).tofile(OUT+".f32")
nm=[f"{i:03d}" for i in range(k)]; nm.insert(INTRO_AT,"intro"); open(LIST,"w").write("".join(f"file '{O}{x}.mp4'\n" for x in nm))
subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",LIST,"-f","f32le","-ar","48000","-ac","2","-i",OUT+".f32","-map","0:v","-map","1:a","-c:v","copy","-af",f"volume=2dB,alimiter=limit={0.62 if NAT else 0.68}:level=0:attack=2:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT+".mp4"],check=True)
print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=nb_frames,duration:format=size","-of","csv=p=0",OUT+".mp4"],capture_output=True,text=True).stdout,"expect",sum(s["n"] for s in SEG)+IN)
