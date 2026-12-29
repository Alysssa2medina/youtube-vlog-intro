# promo reel (1080x1920). python3 reel.py N N ... | python3 reel.py join
import sys,os,subprocess,re,wave,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from render import B,src,tc,put,FONTS,BOLD,THIN,SERIF
O=B+"reel/"; os.makedirs(O,exist_ok=True)
def g(c,a,b,sp=1,**k): return dict(c=c,a=a,b=b,sp=sp,n=round((b-a)/sp*30),**k)
S=[
g("9877",4.55,8.75,mu="deck",top="3:32 AM|Christmas, still wrapping",say=[(4.6,"I have two"),(5.4,"that are sleeping,"),(6.6,"and one that's a"),(7.4,"REALLY GOOD ACTOR.")]),
g("9879",3.85,7.6,loud=1,say=[(3.9,"Nothing is louder than"),(5.0,"wrapping after midnight.")]),
g("9878",7,11,2.6,br=1,loud=1),
g("9884",19,23.5,2.6,mu="jingle",top="Noah's pile"),
g("9884",61,65,2.6),
g("9889",0,2.6,loud=1,top="4:13 AM"),
g("9890",.3,3.6,1.8,top="Damien's pile"),
g("9898",10.5,15,2.6,top="Avah's pile"),
g("9899",24,29,2.8),
g("9900",5.8,7.9,duck=1,say=[(6.0,"Dang it, CHANEL!")]),
g("9911",5,10,2.3,mu="silent",top="6:24 AM|one last job"),
g("9914",.8,3.4,1.2,top="Santa was here"),
g("9914",8,14,1.45,nar="They'll tear through this\\Nin *four minutes.*"),
g("9914",19,24.4,1.45,nar="They'll never know what\\Ntime I *went to bed.*"),
g("9904",3.5,11.5,2,end=1,nar="Full vlog on *YouTube:*\\NLife with us Four"),
]
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: T,RBold,60,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,40,40,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def seg(i):
    s=S[i]; n=s["n"]; d=n/30; L=[]; u=s.get("say",[])
    for k,(t,x) in enumerate(u): put(L,max(0,(t-s["a"])/s["sp"]-.04),(u[k+1][0]-s["a"])/s["sp"]-.04 if k+1<len(u) else d,540,1420,5,BOLD+r"\fs"+("112" if len(x)<20 else "100"),x,r"\fscx88\fscy88\t(0,90,\fscx100\fscy100)")
    if "top" in s:
        m,_,th=s["top"].partition("|"); put(L,0,d,540,300,5,r"\fnRBold\fsp-7\fs"+("190" if len(m)<12 else "160"),m)
        if th: put(L,0,d,540,425,5,THIN+r"\fs78",th)
    if "nar" in s:
        for k,x in enumerate(s["nar"].split("\\N")): put(L,.1,d,540,1370+k*122,5,r"\fnRSerif\fsp-4\fs"+("112" if len(x)>24 else "128"),x,r"\fad(200,0)")
    ap=f"{O}{i:02d}.ass"; open(ap,"w",encoding="utf8").write(HEAD+"\n".join(L)+"\n")
    f=f"setpts=(PTS-STARTPTS)/{s['sp']},fps=30"+(",eq=brightness=0.06:gamma=1.45:saturation=1.1" if s.get("br") else "")+f",scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1,ass={ap}:fontsdir={FONTS},format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-threads","2","-ss",str(s["a"]),"-t",str(d*s["sp"]+.3),"-i",src(s["c"]),"-vf",f,"-an","-frames:v",str(n),"-c:v","libx264","-preset","fast","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",f"{O}{i:02d}.mp4"],check=True)
    N=n*1600; a=np.zeros((N,2),np.float32)
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(d+.1),"-i",src(s["c"]),"-vn","-af","highpass=f=110"+(",afftdn=nr=10:nf=-45" if u else ""),"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
    x=np.frombuffer(raw,np.float32).reshape(-1,2)[:N]; a[:len(x)]=x
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i","-","-af","apad=whole_dur=4,ebur128","-f","null","-"],input=a.tobytes(),capture_output=True).stderr.decode()
    I=float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS",r)[-1]); T=-14.5 if u else -23 if s.get("loud") else -31
    a*=10**(np.clip(T-I,-18,25 if u else 14)/20) if I>-68 else 0
    a=np.tanh(a*1.1)/1.1; k=1440; w=np.linspace(0,1,k,dtype=np.float32)[:,None]; a[:k]*=w; a[-k:]*=w[::-1]; a.astype(np.float32).tofile(f"{O}{i:02d}.f32"); print(i,s["c"],round(d,2),I,flush=True)
def join():
    NAT=os.environ.get("NATURAL")=="1"; OUT=B+("reel_natural.mp4" if NAT else "reel.mp4")   # NATURAL=1: only the real sound
    import types; sys.argv=["x",""]; LV=dict(silent=6.5,deck=1,jingle=2.5)
    a=np.vstack([np.fromfile(f"{O}{i:02d}.f32",np.float32).reshape(-1,2) for i in range(len(S))]); n=len(a); gn=np.zeros(n,np.float32); ch=[]; p=0
    for s in S:
        if "mu" in s: ch.append((p,s["mu"]))
        m=s["n"]*1600; gn[p:p+m]=10**((-13 if s.get("say") else -4 if s.get("loud") else 2)/20); p+=m
    ch.append((n,None)); out=np.zeros((n,2),np.float32)
    for (x,m),(y,_) in zip(ch,ch[1:]):
        w=wave.open(f"{B}mus/{m}.wav"); t=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768; L=min(y-x+14400,n-x); t=np.tile(t,(L//len(t)+1,1))[:L]*10**(LV[m]/20)
        t[:2400]*=np.linspace(0,1,2400)[:,None]; t[-14400:]*=np.linspace(1,0,14400)[:,None]; out[x:x+L]+=t
    k=6000; c=np.cumsum(np.pad(gn,(k,k),mode="edge"),dtype=np.float64); gn=((c[2*k:]-c[:-2*k])/(2*k))[:n].astype(np.float32)
    if NAT:
        p=0
        for s in S:
            m=s["n"]*1600
            if not s.get("say") and not s.get("loud"): a[p:p+m]=np.tanh(a[p:p+m]*10**(5/20))
            p+=m
    else: a+=out*gn[:,None]
    a[-24000:]*=np.linspace(1,0,24000,dtype=np.float32)[:,None]; a.astype(np.float32).tofile(OUT+".f32")
    open(O+"l.txt","w").write("".join(f"file '{O}{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",O+"l.txt","-f","f32le","-ar","48000","-ac","2","-i",OUT+".f32","-map","0:v","-map","1:a","-c:v","copy","-af","volume=2dB,alimiter=limit=0.68:level=0:attack=2:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",OUT],check=True)
    print(subprocess.run(["ffprobe","-v","error","-show_entries","stream=codec_name,nb_frames,duration:format=size","-of","csv=p=0",OUT],capture_output=True,text=True).stdout,"expect",sum(s["n"] for s in S))
if __name__=="__main__":
    if sys.argv[1]=="join": join()
    else: [seg(int(i)) for i in sys.argv[1:]]
