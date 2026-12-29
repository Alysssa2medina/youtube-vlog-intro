# python3 render.py N N ...   draws segments of the cut list. Work folder: $NS_WORK (n/ = prepared clips)
import sys,os,subprocess,re,numpy as np
sys.path.insert(0,os.path.dirname(os.path.abspath(__file__))); from edl import SEG
B=os.environ["NS_WORK"].rstrip("/")+"/"; O=B+"seg/"; os.makedirs(O,exist_ok=True); SR=48000
def src(c): f=f"{B}n/{c}s.mp4"; return f if os.path.exists(f) else f"{B}n/{c}.mp4"
tc=lambda x:f"0:{int(max(0,x)//60):02d}:{max(0,x)%60:05.2f}"
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1920
PlayResY: 1080
WrapStyle: 0
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: Sub,Inter,56,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,1.5,2,200,200,60,1
Style: Nar,Inter,60,&H00C8F0FF,&H00FFFFFF,&H00101010,&H80000000,-1,-1,0,0,100,100,0,0,1,4,2,2,160,160,60,1
Style: Tag,Inter,48,&H00FFFFFF,&H00FFFFFF,&H002A1ED0,&H002A1ED0,-1,0,0,0,100,100,0,0,3,16,0,7,70,80,70,1
Style: Big,Inter ExtraBold,170,&H00FFFFFF,&H00FFFFFF,&H002A1ED0,&H80000000,-1,0,0,0,100,100,2,0,1,6,4,5,60,60,0,1
Style: Med,Inter,58,&H00FFFFFF,&H00FFFFFF,&H00101010,&H80000000,-1,0,0,0,100,100,0,0,1,4,2,5,60,60,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def ass(i,s,d):
    L=[]; e=lambda a,b,st,t:L.append(f"Dialogue: 0,{tc(a)},{tc(b)},{st},,0,0,0,,{t}"); u=s.get("say",[])
    for k,(t,x) in enumerate(u):
        a=max(0,(t-s["a"])/s["sp"]-.05); n=(u[k+1][0]-s["a"])/s["sp"]-.05 if k+1<len(u) else d
        e(a,min(n,d,a+max(1.6,.075*len(x)+.8)),"Sub",x)
    if "nar" in s: e(.2,d-.05,"Nar",r"{\fad(250,150)}"+s["nar"])
    if "nar2" in s: e(1.1,d,"Nar",r"{\fad(200,0)}"+s["nar2"])
    if "tag" in s: e(.15,min(d-.05,4),"Tag",r"{\fad(200,200)}"+s["tag"])
    if "big" in s: e(.2,d,"Big",r"{\fad(300,0)\pos(960,470)}"+s["big"][0]); e(.7,d,"Med",r"{\fad(300,0)\pos(960,610)}"+s["big"][1])
    if s["k"]=="E": e(.2,d,"Big",r"{\fad(400,0)\fs120\pos(960,470)}Thanks for watching!"); e(.7,d,"Med",r"{\fad(400,0)\pos(960,600)}Like, comment and subscribe  •  @dailylifewithus4")
    p=f"{O}{i:03d}.ass"; open(p,"w",encoding="utf8").write(HEAD+"\n".join(L)+"\n"); return p
def seg(i):
    s=SEG[i]; n=s["n"]; d=n/30; ap=ass(i,s,d); out=f"{O}{i:03d}.mp4"; sig=repr(s); sp=out[:-3]+"sig"
    if os.path.exists(out) and os.path.exists(sp) and open(sp).read()==sig: return
    if s["k"] in "PE":
        ins=["-loop","1","-framerate","30","-i",B+"photo.jpg"]; z=f"1+0.10*on/{n}"
        f=f"[0]crop=iw:iw*9/16:0:(ih-iw*9/16)*0.42,scale=3840:2160,zoompan=z='{z}':x='(iw-iw/zoom)*0.45':y='(ih-ih/zoom)*0.55':d=1:s=1920x1080:fps=30"+(",gblur=sigma=16,eq=brightness=-0.12" if s["k"]=="E" else "")
    else:
        ins=[]
        for c,a in s["c"]: ins+=["-ss",f"{a}","-t",f"{d*s['sp']+.3:.3f}","-i",src(c)]
        pre=f"setpts=(PTS-STARTPTS)/{s['sp']},fps=30"+(",eq=brightness=0.06:gamma=1.45:saturation=1.1" if s.get("br") else ""); cy=s.get("cy",.5)
        if s["k"]=="A":
            f=f"[0]{pre},split[a][b];[a]crop=iw:iw:0:'max(0,min(ih-iw,ih*{cy}-iw/2))',scale=1080:1080:flags=lanczos[f];[b]scale=270:480,crop=270:152,gblur=sigma=10,eq=brightness=-0.13:saturation=0.9,scale=1920:1080[g];[g][f]overlay=420:0"
        elif s["k"]=="C": f=f"[0]{pre},crop=iw:trunc(iw*9/32)*2:0:'ih*{cy}-oh/2',scale=1920:1080:flags=lanczos"
        else:
            g=[f"[{j}]{pre},"+("crop=iw*0.8:iw*0.8*1.7088:iw*0.0:ih-oh" if s.get("low")==j else "crop=iw:iw*1.7088:0:(ih-oh)/2")+f",scale=632:1080,setsar=1[t{j}]" for j in range(3)]
            f=";".join(g)+";[t0]pad=644:1080:0:0:white[p0];[t1]pad=644:1080:0:0:white[p1];[p0][p1][t2]hstack=3"
    f+=f",setsar=1,tpad=stop_mode=clone:stop_duration=1,ass={ap}"
    if s["k"]=="E": f+=f",fade=t=out:st={d-1}:d=1"
    if s["k"]=="P": f+=",fade=t=in:st=0:d=0.5"
    subprocess.run(["ffmpeg","-v","error","-threads","2",*ins,"-filter_complex",f+",format=yuv420p[o]","-map","[o]","-an","-frames:v",str(n),"-c:v","libx264","-preset","veryfast","-crf","19","-maxrate","14M","-bufsize","28M","-pix_fmt","yuv420p","-profile:v","high","-g","60","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",out],check=True)
    aud(i,s,n); open(sp,"w").write(sig)
def aud(i,s,n):
    N=n*1600; a=np.zeros((N,2),np.float32); I=None
    if s["c"] and not s.get("mute"):
        raw=subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(n/30+.1),"-i",src(s["c"][0][0]),"-vn","-af","highpass=f=110"+(",afftdn=nr=10:nf=-45" if s.get("say") else ""),"-ac","2","-ar","48000","-f","f32le","-"],capture_output=True).stdout
        x=np.frombuffer(raw,np.float32).reshape(-1,2)[:N]; a[:len(x)]=x
        r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i","-","-af","apad=whole_dur=4,ebur128","-f","null","-"],input=a.tobytes(),capture_output=True).stderr.decode()
        I=float(re.findall(r"I:\s+(-?[\d.]+|-inf) LUFS",r)[-1]); T=-16 if s.get("say") else -23 if s.get("loud") else -31
        a*=10**(np.clip(T-I,-18,24 if s.get("say") else 14)/20) if I>-68 else 0
        a=np.tanh(a*1.1)/1.1; k=1440; w=np.linspace(0,1,k,dtype=np.float32)[:,None]; a[:k]*=w; a[-k:]*=w[::-1]
    a.astype(np.float32).tofile(f"{O}{i:03d}.f32"); print(i,s["k"],round(n/30,1),"I",I,flush=True)
if __name__=="__main__":
    for i in map(int,sys.argv[1:]): seg(i)
