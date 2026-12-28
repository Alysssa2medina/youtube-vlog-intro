import sys,os,subprocess,re
import numpy as np
from paths import R; O=R+"sh/"; FPS=30; SR=48000; W,H=1080,1920
def g(c,a,b,x=None,**k): return dict(c="IMG_"+c,a=a,b=b,x=x,**k)
# x: [(clip time, centre 0..1)], face="right",sq=1/"largest" -> camera follows that face
S=[
g("6772",2.45,5.95,face="right",sq=1,bl=[(4.18,4.62)],sub=[(2.5,"Finally, after like"),(3.55,"THREE HOURS"),(4.05,"on the f***ing road,"),(5.3,"we're here.")]),
g("6772",7.15,10.95,face="right",sq=1,bl=[(9.78,10.1)],sub=[(7.2,"We're, like, on the verge"),(8.15,"of irritation."),(9.35,"Nobody f***ing"),(10.1,"talked to each other.")]),
g("6773",7.95,9.4,[(7.95,.40),(9.4,.40)],sub=[(8.0,"Your car is about"),(8.75,"to get TOWED.")]),
g("6773",33.65,38.0,[(33.65,.42),(34.1,.62),(34.4,.80),(36.6,.80),(37.0,.45),(38,.42)],sub=[(33.7,"We're gonna come out"),(34.85,"all full and happy"),(35.65,"to go to Bruno Mars"),(36.85,"and there's NO CAR.")]),
g("6773",81.7,83.8,[(81.7,.66),(83.8,.68)],sub=[(81.75,"Was that the tow truck"),(82.65,"that needed to tow my car?")]),
g("6773",84.6,85.5,[(84.6,.70),(85.5,.80)],sub=[(84.65,"What tow truck?")]),
g("6773",87.5,89.4,[(87.5,.74),(89.4,.74)],sub=[(87.55,"Oh, it's a parking"),(88.4,"ticket meter, dude.")]),
g("6773",49.65,51.1,[(49.65,.45),(49.87,.55),(50.13,.62),(50.4,.22),(51.1,.22)],bl=[(49.75,50.08)],sub=[(49.7,"F***ing love L.A.")]),
g("6779",39.5,42.8,face="right",sq=1,sub=[(39.55,"This is a Little Toxica."),(41.75,"Like, I'm a little toxica.")]),
g("6779",43.3,45.3,face="right",x=[(43.3,.80),(43.7,.74),(44.2,.62),(45.3,.62)],sub=[(43.35,"But she is WAY toxica.")]),
g("6789",2.5,4.45,[(2.5,.50),(4.45,.47)],sub=[(2.55,"FLOOR ENTRY, baby!")]),
g("6797",11.0,12.95,[(11.0,.33),(12.95,.38)],au=("6797",13.3),bl=[(14.55,14.72)],sub=[(11.05,"I love you, Bruno, but"),(11.85,"I can make this s*** at home.")]),
g("6832",22.0,24.3,[(22,.42),(24.3,.42)],sub=[(22.85,"Wow, look how pretty.")]),
g("6834",0.2,3.5,[(0.2,.48),(1.6,.48),(3.5,.44)],au=("6839",3.0),sub=[(1.3,"Show was A-plus-plus."),(2.55,"It was really good.")]),
g("6839",17.7,18.85,[(17.7,.46),(18.85,.42)],bl=[(17.84,18.16),(18.48,18.75)],sub=[(17.72,"It was f***ing hot as f***!")]),
g("6843",17.25,21.4,[(17.25,.45),(21.4,.50)],sq=1,bl=[(20.12,20.66)],sub=[(17.3,"All right, sister?"),(18.8,"To eat some more food"),(19.75,"that we don't"),(20.1,"motherf***ing need.")]),
]
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Inter ExtraBold,82,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,7,2,2,90,120,470,1
Style: Top,Inter ExtraBold,66,&H00FFFFFF,&H00FFFFFF,&H002A1ED0,&H002A1ED0,-1,0,0,0,100,100,0,0,3,20,0,8,90,90,225,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
tc=lambda x:f"0:{int(max(0,x)//60):02d}:{max(0,x)%60:05.2f}"
def follow(s):
    from face import Face
    sk=Face(pick=s["face"]); d=s["b"]-s["a"]
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(d),"-i",R+"raw/"+s["c"]+".MOV","-vf","fps=10,scale=640:360","-pix_fmt","bgr24","-f","rawvideo","-"],capture_output=True).stdout
    f=np.frombuffer(raw,np.uint8).reshape(-1,360,640,3); xs=[]
    for q in f:
        l=sk.find(q)
        if l is not None: sk.prev=l; xs.append(float(l[:,0].min()+l[:,0].max())/2/640)
        else: xs.append(np.nan)
    x=np.array(xs); k=np.arange(len(x)); ok=~np.isnan(x); print(s["c"],"faces",ok.sum(),"/",len(x)); x=np.interp(k,k[ok],x[ok])
    ker=np.exp(-.5*(np.arange(-8,9)/3.)**2); ker/=ker.sum(); x=np.convolve(np.pad(x,8,mode="edge"),ker,"valid")-(.12 if s.get("sq") else 0)
    return [(s["a"]+i/10,float(v)) for i,v in enumerate(x)][::2]
def seg(i):
    s=S[i]; n=round((s["b"]-s["a"])*FPS); d=n/FPS; kx=s["x"] or follow(s)
    e=f"{kx[-1][1]:.4f}"
    for (t0,x0),(t1,x1) in reversed(list(zip(kx,kx[1:]))): e=f"if(lt(t,{t1-s['a']:.3f}),{x0:.4f}+({x1-x0:.4f})*(t-{t0-s['a']:.3f})/{t1-t0:.3f},{e})"
    L=[]; u=s["sub"]
    for k,(t,x) in enumerate(u):
        a=max(0,t-s["a"]-.04); b=u[k+1][0]-s["a"]-.04 if k+1<len(u) else d
        L.append(f"Dialogue: 0,{tc(a)},{tc(b)},Sub,,0,0,0,,{{\\fscx88\\fscy88\\t(0,90,\\fscx100\\fscy100)}}{x}")
    if i==0: L.append(f"Dialogue: 1,0:00:00.00,{tc(d)},Top,,0,0,0,,Going to see Bruno Mars\\Nwith my family")
    if i==len(S)-1: L.append(f"Dialogue: 1,{tc(1.5)},{tc(d)},Top,,0,0,0,,{{\\fad(200,0)}}Full vlog on YouTube:\\NLife with us Four")
    ap=f"{O}{i:02d}.ass"; open(ap,"w").write(HEAD+"\n".join(L)+"\n"); out=f"{O}{i:02d}.mp4"
    sq=s.get("sq"); FH=1080 if sq else H
    if sq: cv=f"fps=30,crop=w=ih:h=ih:x='max(0,min(iw-ow,iw*({e})-ow/2))':y=0,scale=1080:1080:flags=lanczos,setsar=1"
    else: cv=f"fps=30,crop=w=trunc(ih*9/16/2)*2:h=ih:x='max(0,min(iw-ow,iw*({e})-ow/2))':y=0,scale={W}:{H}:flags=lanczos,setsar=1"
    BG="split[a][b];[b]scale=270:270,crop=152:270,gblur=sigma=9,eq=brightness=-0.10:saturation=0.9,scale=1080:1920[c];[c][a]overlay=0:400" if sq else "null"
    dec=["ffmpeg","-v","error","-threads","3","-ss",str(s["a"]),"-t",str(d+.6),"-i",R+"raw/"+s["c"]+".MOV"]
    enc=["-an","-frames:v",str(n),"-c:v","libx264","-preset","fast","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",out]
    if s.get("face"):
        from face import frame_filter
        sk=frame_filter("largest")
        p=subprocess.Popen(dec+["-vf",cv+",scale=in_color_matrix=bt709:in_range=tv","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
        q=subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s",f"{W}x{FH}","-r","30","-i","-","-vf",f"scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,{BG},ass={ap}",*enc],stdin=subprocess.PIPE)
        last=None
        for k in range(n):
            b=p.stdout.read(W*FH*3)
            if len(b)==W*FH*3: last=sk(np.frombuffer(b,np.uint8).reshape(FH,W,3))
            q.stdin.write(last.tobytes())
        p.stdout.close(); p.kill(); q.stdin.close(); assert q.wait()==0
    else: subprocess.run(dec+["-vf",cv+f",{BG},tpad=stop_mode=clone:stop_duration=1,ass={ap}",*enc],check=True)
    N=n*SR//FPS; ac,at=("IMG_"+s["au"][0],s["au"][1]) if s.get("au") else (s["c"],s["a"])
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(at),"-t",str(d+.1),"-i",R+"raw/"+ac+".MOV","-map","0:a:0","-af","aresample=48000,highpass=f=90","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); a=np.vstack([a,np.zeros((max(0,N-len(a)),2),np.float32)])[:N]
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i","-","-af","apad=whole_dur=4,ebur128","-f","null","-"],input=a.tobytes(),capture_output=True).stderr.decode()
    I=float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS",r)[-1]); a*=10**(np.clip(-14.5-I,-18,15)/20)
    for x,y in s.get("bl",[]):
        u0,v=max(0,int((x-at)*SR)),min(N,int((y-at)*SR)); t=np.arange(v-u0)/SR
        a[u0:v]=(0.07*np.sin(2*np.pi*1000*t)*np.minimum(1,np.minimum(t,t[::-1])/.008))[:,None]
    f=int(.03*SR); w=np.linspace(0,1,f,dtype=np.float32)[:,None]; a[:f]*=w; a[-f:]*=w[::-1]
    a.astype(np.float32).tofile(f"{O}{i:02d}.f32"); print(i,s["c"],n/FPS,"I",I,flush=True)
def join():
    k=range(len(S)); open(O+"l.txt","w").write("".join(f"file '{O}{i:02d}.mp4'\n" for i in k))
    open(O+"a.f32","wb").write(b"".join(open(f"{O}{i:02d}.f32","rb").read() for i in k))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",O+"l.txt","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-map","0:v","-map","1:a","-c:v","copy","-af","alimiter=limit=0.84:level=0:attack=3:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",R+"short.mp4"],check=True)
if __name__=="__main__":
    if sys.argv[1]=="join": join()
    else: [seg(int(i)) for i in sys.argv[1:]]
