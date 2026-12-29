# Short reels with words on screen (1080x1920). python3 reels.py recap|night [shot numbers | join]
# Work folder: $REEL_WORK (n/ = prepared clips, *.wav = music). Finished file: $REEL_WORK/<name>.mp4
import sys,os,subprocess,re,wave,numpy as np
B=os.environ["REEL_WORK"].rstrip("/")+"/"; R=sys.argv[1]; O=f"{B}{R}/"; os.makedirs(O,exist_ok=True)
def g(c,a,d,sp=1,**k): return dict(c=c,a=a,n=round(d*30),sp=sp,**k)   # clip, start, seconds on screen, speed
# st: "bold" = big slanted title, "|" then a thin line under it.  "serif" = magazine style, *word* = italic
REELS=dict(
recap=dict(mu=None,gain=0,st="bold",fx=[("slideup",.05,-15),("pop",2.5,-5),("cheer",2.6,-7),("boing",4.55,-6),("pop",5.5,-6),("womp",6.55,-9),("sparkle",8.5,-6),
 ("pop",10.55,-4),("pop",10.8,-4),("pop",11.05,-4),("boing",11.6,-8),("slidedown",13.35,-9),("rimshot",14.1,-3)],S=[
 g("A36",0,2.5,1,y=1500,t="What 2026\\NTaught Me|as a single mom of three"),
 g("sofi",0,1,1.2,y=1590,t="Go to the\\NConcert|the laundry can wait"),
 g("stage",0,1,1.4,y=1590,t="Go to the\\NConcert|the laundry can wait"),
 g("box",.1,2,1.3,y=1560,t="Do the\\NExtra Thing|boxes, bows & elf faces"),
 g("9889",.4,2,1,y=1430,t="Tired? Show\\NUp Anyway|4:13 AM, still wrapping"),
 g("9914",15.5,2,2.2,y=1430,t="You Are\\Nthe Magic|wrapping, bows & no sleep"),
 g("game",.4,2,1,y=1500,t="One More\\NGame|family, red cups & loud laughs"),
 g("B37",0,3,.88,y=1690,fs=128,t="Just Getting Started|37, three kids & big plans"),
]),
night=dict(mu=None,gain=5,st="serif",fx=[("crickets",.3,-17),("boing",3.05,-10),("pop",4.3,-8),("scratch",5.55,-8),("womp",8.2,-14),("tiptoe",10.65,-12),("sparkle",13.4,-9),("alarm",20.0,-17)],S=[
 g("9872",.1,3,.8,t="Nobody saw me at\\N*3:29* in the *morning.*"),
 g("9884",19,2.6,1.6,amb=1,t="One more box.\\NOne more *bow.*"),
 g("9881",.4,2.5,1.2,amb=1,t="Nobody saw the\\N*beautiful* mess."),
 g("9889",.3,2.5,1,t="Or me, still up\\Nat *4:13.*"),
 g("9911",4.6,2.8,2,amb=1,t="For the kids who\\Nstill *believe.*"),
 g("9914",8.5,6.4,2.1,amb=1,t="But I got to\\Nsee it *first.*"),
 g("9916",1.2,2.4,1,t="6:36 AM.\\N*Night shift* over."),
 g("9914",25,3.4,1.3,end=1,amb=1,t="Send this to the mom\\Nwho *never clocks out.*"),
]))
S=REELS[R]["S"]; FONTS=B+"inst"   # RBold, RThin, RSerif, RSerifIt
def src(c): f=f"{B}n/{c}s.mp4"; return f if os.path.exists(f) else f"{B}n/{c}.mp4"
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: T,RBold,150,&H00FFFFFF,&H00FFFFFF,&H00000000,&H00000000,0,0,0,0,100,100,0,0,1,0,0,5,20,20,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def seg(i):
    s=S[i]; n=s["n"]; d=n/30; ap=f"{O}{i:02d}.ass"; same=i and S[i-1]["t"]==s["t"]; y=s.get("y",1330)
    fx="" if same or i==0 else r"\fad(160,0)"; big,_,sub=s["t"].partition("|"); L=[]
    def ln(x,yy,tag):   # soft shadow underneath, clean white letters on top
        L.append(f"Dialogue: 0,0:00:00.00,0:01:00.00,T,,0,0,0,,{{\\pos(540,{yy+4}){fx}{tag}\\1c&H000000&\\3c&H000000&\\bord6\\blur16\\1a&H48&\\3a&H48&}}{x}")
        L.append(f"Dialogue: 1,0:00:00.00,0:01:00.00,T,,0,0,0,,{{\\pos(540,{yy}){fx}{tag}}}{x}")
    rows=big.split("\\N")
    if REELS[R]["st"]=="bold":
        for k,x in enumerate(rows): ln(x,y-200+k*172,r"\fnRBold\fsp"+("-3" if s.get("fs") else "-8")+r"\fs"+str(s.get("fs",204)))
        ln(sub,y-200+len(rows)*172-(55 if len(rows)>1 else 80),r"\fnRThin\fs78\fsp0")
    else:
        for k,x in enumerate(rows): ln(re.sub(r"\*(.+?)\*",r"{\\fnRSerifIt}\1{\\fnRSerif}",x),y+k*122-61,r"\fnRSerif\fs146\fsp-4")
    open(ap,"w",encoding="utf8").write(HEAD+"\n".join(L)+"\n")
    f=f"setpts=(PTS-STARTPTS)/{s['sp']},fps=30,scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1"+(",eq=brightness=-0.05" if s.get("end") else "")+f",ass={ap}:fontsdir={FONTS}"+(f",fade=t=out:st={d-0.6}:d=0.6" if s.get("end") else "")+",format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-threads","2","-ss",str(s["a"]),"-t",f"{d*s['sp']+.2:.3f}","-i",src(s["c"]),"-vf",f,"-an","-frames:v",str(n),"-c:v","libx264","-preset","fast","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",f"{O}{i:02d}.mp4"],check=True); print(R,i,s["c"],flush=True)
def join():
    N=sum(s["n"] for s in S)*1600; mu=REELS[R]["mu"]; m=np.zeros((1,2),np.float32)   # mu=None: no music, sound effects only
    if mu: w=wave.open(f"{B}{mu}.wav"); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    o=np.zeros((N,2),np.float32); k=min(N,len(m)); o[:k]=m[:k]*10**(REELS[R]["gain"]/20); p=0
    for s in S:
        L=s["n"]*1600
        if s.get("amb"):   # soft real room sound (paper, tape, powder)
            x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(L/48000),"-i",src(s["c"]),"-vn","-af","highpass=f=110,loudnorm=I=-30:TP=-6","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:L].copy()
            e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/4800)[:,None]; o[p:p+len(x)]+=x*e
        p+=L
    dk=np.ones(N,np.float32); fx=np.zeros((N,2),np.float32)
    for name,at,db in REELS[R].get("fx",[]):   # sound effects: name, second, loudness. Music dips under them
        w=wave.open(f"{B}sfx/{name}.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768*10**(db/20); q=int(at*48000); x=x[:N-q]; fx[q:q+len(x)]+=x
        if len(x)>20000: dk[q:q+len(x)]=.42 if name=="womp" else .6
    h=2400; c=np.cumsum(np.pad(dk,(h,h),mode="edge"),dtype=np.float64); dk=((c[2*h:]-c[:-2*h])/(2*h))[:N].astype(np.float32); o=o*dk[:,None]+fx
    F=24000; o[-F:]*=np.linspace(1,0,F,dtype=np.float32)[:,None]; o.astype(np.float32).tofile(O+"a.f32")
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr; I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1]); G=-15-I if mu else -3-20*np.log10(np.abs(o).max())
    open(O+"l.txt","w").write("".join(f"file '{O}{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",O+"l.txt","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-map","0:v","-map","1:a","-c:v","copy","-af",f"volume={G:.2f}dB,alimiter=limit=0.7:level=0:attack=2:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{B}{R}.mp4"],check=True)
    print(R,"expect",N//1600,subprocess.run(["ffprobe","-v","error","-count_packets","-show_entries","stream=codec_name,nb_read_packets,duration:format=size","-of","csv=p=0",f"{B}{R}.mp4"],capture_output=True,text=True).stdout.split())
if sys.argv[2:]==["join"]: join()
else: [seg(int(i)) for i in (sys.argv[2:] or range(len(S)))]
