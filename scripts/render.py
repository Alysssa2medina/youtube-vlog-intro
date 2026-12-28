import sys,os,subprocess,re
import numpy as np
from edl import SEG
from paths import R; O=R+"seg/"; os.makedirs(O,exist_ok=True); FPS=30; SR=48000
def tc(x): x=max(0,x); return f"{int(x//3600)}:{int(x%3600//60):02d}:{x%60:05.2f}"
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Inter,54,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3.5,1.5,2,200,200,62,1
Style: Tag,Inter,46,&H00FFFFFF,&H00FFFFFF,&H002A1ED0,&H002A1ED0,-1,0,0,0,100,100,0,0,3,16,0,7,80,80,76,1
Style: Big,Inter ExtraBold,170,&H00FFFFFF,&H00FFFFFF,&H002A1ED0,&H80000000,-1,0,0,0,100,100,2,0,1,6,4,5,60,60,0,1
Style: Med,Inter,58,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,3,2,5,60,60,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ass(i,s,d):
    L=[]; e=lambda a,b,st,t: L.append(f"Dialogue: 0,{tc(a)},{tc(b)},{st},,0,0,0,,{t}")
    u=s.get("sub",[])
    for k,(t,x) in enumerate(u):
        a=max(0,t-s["a"]-.05); n=u[k+1][0]-s["a"]-.05 if k+1<len(u) else d
        e(a,min(n,d,a+max(1.4,.075*len(x)+.7)),"Sub",x)
    if "tag" in s: e(.25,min(d-.1,3.6),"Tag",r"{\fad(250,250)}"+s["tag"])
    if "big" in s:
        e(.2,d,"Big",r"{\fad(300,0)\pos(960,215)}"+s["big"][0]); e(.7,d,"Med",r"{\fad(300,0)\pos(960,345)}"+s["big"][1])
    if s.get("end"):
        e(.3,d,"Big",r"{\fad(400,0)\fs120\pos(960,190)}Thanks for watching!"); e(.8,d,"Med",r"{\fad(400,0)\pos(960,310)}Like, comment and subscribe  •  @dailylifewithus4")
    p=f"{O}{i:03d}.ass"; open(p,"w",encoding="utf8").write(HEAD+"\n".join(L)+"\n"); return p
def vf(s):
    f=[]
    if s.get("rot")==180: f.append("hflip,vflip")
    if s.get("rot")=="side": f.append("transpose=%d"%s.get("tr",2))
    if "crop" in s: x,y,w=s["crop"]; f.append(f"crop=iw*{w}:ih*{w}:iw*{x}:ih*{y}")
    tall=s["c"].startswith("707")
    f.append("fps=30,scale=1920:1080:force_original_aspect_ratio=increase:flags=bicubic,crop=1920:1080,setsar=1")
    if s.get("end"): f.append("gblur=sigma=14,eq=brightness=-0.12")
    return ",".join(f)
def seg(i):
    s=SEG[i]; n=round((s["b"]-s["a"])*FPS); d=n/FPS; src=f'{R}raw/{s["c"]}.MOV'; out=f"{O}{i:03d}.mp4"; ap=ass(i,s,d)
    sig=repr(s); sp=f"{O}{i:03d}.sig"
    if os.path.exists(out) and os.path.exists(sp) and open(sp).read()==sig: return
    pre=["-display_rotation","0"] if s.get("rot") else []
    dec=["ffmpeg","-v","error","-threads","3",*pre,"-ss",str(s["a"]),"-i",src]
    fade=f",fade=t=out:st={d-1}:d=1" if s.get("end") else ""
    enc=["-an","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","20","-maxrate","12M","-bufsize","24M","-pix_fmt","yuv420p","-profile:v","high","-g","60","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",out]
    o2="scale=out_color_matrix=bt709:out_range=tv,format=yuv420p,"
    if s.get("s"):
        from face import frame_filter
        sk=frame_filter(s["s"])
        p=subprocess.Popen(dec+["-t",str(d+.5),"-vf",vf(s)+",scale=in_color_matrix=bt709:in_range=tv","-pix_fmt","bgr24","-f","rawvideo","-"],stdout=subprocess.PIPE)
        q=subprocess.Popen(["ffmpeg","-v","error","-f","rawvideo","-pix_fmt","bgr24","-s","1920x1080","-r","30","-i","-","-vf",o2+f"ass={ap}"+fade,*enc],stdin=subprocess.PIPE)
        last=None
        for k in range(n):
            b=p.stdout.read(1920*1080*3)
            if len(b)==1920*1080*3: last=sk(np.frombuffer(b,np.uint8).reshape(1080,1920,3))
            q.stdin.write(last.tobytes())
        p.stdout.close(); p.kill(); q.stdin.close(); assert q.wait()==0
    else:
        subprocess.run(dec+["-t",str(d+1),"-vf",vf(s)+f",tpad=stop_mode=clone:stop_duration=1,ass={ap}"+fade,*enc],check=True)
    aud(i,s,n); open(sp,"w").write(sig)
def aud(i,s,n):
    N=n*SR//FPS; src=f'{R}raw/{s["c"]}.MOV'
    af="aresample=48000"+("" if s.get("m") else ",highpass=f=90")
    raw=subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(n/FPS+.1),"-i",src,"-map","0:a:0","-af",af,"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
    a=np.frombuffer(raw,np.float32).reshape(-1,2).copy(); a=np.vstack([a,np.zeros((max(0,N-len(a)),2),np.float32)])[:N]
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i","-","-af","ebur128","-f","null","-"],input=a.tobytes(),capture_output=True).stderr.decode()
    I=float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS",r)[-1]); T=-26 if s.get("end") else -18 if (s.get("m") or s.get("q")) else -16
    g=np.clip(T-I,-18,15) if np.isfinite(I) and I>-65 else 0; a*=10**(g/20)
    for x,y in s.get("bl",[]):
        u,v=max(0,int((x-s["a"])*SR)),min(N,int((y-s["a"])*SR)); t=np.arange(v-u)/SR
        if s.get("m"): a[u:v]=0
        else: a[u:v]=(0.055*np.sin(2*np.pi*1000*t)*np.minimum(1,np.minimum(t,t[::-1])/.008))[:,None]
    f=int((.25 if s.get("m") or s.get("q") else .03)*SR); w=np.linspace(0,1,f,dtype=np.float32)[:,None]; a[:f]*=w; a[-f:]*=w[::-1]
    if s.get("end"): k=2*SR; a[-k:]*=np.linspace(1,0,k)[:,None]
    a.astype(np.float32).tofile(f"{O}{i:03d}.f32"); print(i,s["c"][:9],f"{n/FPS:.1f}s I={I} g={g:.1f}",flush=True)
if __name__=="__main__":
    for i in map(int,sys.argv[1:]): seg(i)
