# Short reels with words on screen (1080x1920). python3 reels.py recap|night [shot numbers | join]
# Work folder: $REEL_WORK (n/ = prepared clips, *.wav = music). Finished file: $REEL_WORK/<name>.mp4
import sys,os,subprocess,re,wave,numpy as np
B=os.environ["REEL_WORK"].rstrip("/")+"/"; R=sys.argv[1]; O=f"{B}{R}/"; os.makedirs(O,exist_ok=True)
def g(c,a,d,sp=1,**k): return dict(c=c,a=a,n=round(d*30),sp=sp,**k)   # clip, start, seconds on screen, speed
REELS=dict(
recap=dict(mu="pop",gain=0,S=[
 g("A36",0,2.5,1,y=1480,big=1,t="What 2026\\Ntaught me as\\Na single mom"),
 g("sofi",0,1,1.2,t="Go to the concert."),
 g("stage",0,1,1.4,t="Go to the concert."),
 g("box",.1,2,1.3,y=1530,t="Do the extra thing.\\NThey notice."),
 g("9889",.4,2,1,t="Be tired.\\NShow up anyway."),
 g("9914",15.5,2,2.2,t="The magic was you\\Nthe whole time."),
 g("game",.4,2,1,y=1560,t="Say yes to\\None more game."),
 g("B37",0,3,.88,y=1640,t="37, and I'm just\\Ngetting started."),
]),
night=dict(mu="silent",gain=5,S=[
 g("9872",.1,3,.8,t="Nobody saw me\\Nat 3:29 in the morning."),
 g("9884",19,2.6,1.6,amb=1,t="Nobody saw me wrapping\\None more. And one more."),
 g("9881",.4,2.5,1.2,t="Nobody saw the mess."),
 g("9889",.3,2.5,1,t="Nobody saw me still up\\Nat 4:13."),
 g("9911",4.6,2.8,2,amb=1,t="Nobody saw who made\\NSanta's footprints."),
 g("9914",8.5,6.4,2.1,t="But I got to\\Nsee it first."),
 g("9916",1.2,2.4,1,t="6:36 AM.\\NNight shift over."),
 g("9914",25,3.4,1.3,end=1,t="Send this to a mom\\Nwho worked the night shift."),
]))
S=REELS[R]["S"]
def src(c): f=f"{B}n/{c}s.mp4"; return f if os.path.exists(f) else f"{B}n/{c}.mp4"
HEAD="""[Script Info]
ScriptType: v4.00+
PlayResX: 1080
PlayResY: 1920
WrapStyle: 2
ScaledBorderAndShadow: yes
[V4+ Styles]
Format: Name,Fontname,Fontsize,PrimaryColour,SecondaryColour,OutlineColour,BackColour,Bold,Italic,Underline,StrikeOut,ScaleX,ScaleY,Spacing,Angle,BorderStyle,Outline,Shadow,Alignment,MarginL,MarginR,MarginV,Encoding
Style: T,Inter ExtraBold,74,&H00FFFFFF,&H00FFFFFF,&H00101010,&H90000000,-1,0,0,0,100,100,0,0,1,7,3,5,80,120,0,1
[Events]
Format: Layer,Start,End,Style,Name,MarginL,MarginR,MarginV,Effect,Text
"""
def seg(i):
    s=S[i]; n=s["n"]; d=n/30; ap=f"{O}{i:02d}.ass"; same=i and S[i-1]["t"]==s["t"]
    fx="" if same or i==0 else r"\fad(120,0)\fscx92\fscy92\t(0,120,\fscx100\fscy100)"
    open(ap,"w",encoding="utf8").write(HEAD+f"Dialogue: 0,0:00:00.00,0:00:{d+.5:05.2f},T,,0,0,0,,{{\\pos(520,{s.get('y',1330)}){fx}{chr(92)+'fs104' if s.get('big') else ''}}}{s['t']}\n")
    f=f"setpts=(PTS-STARTPTS)/{s['sp']},fps=30,scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1"+(",eq=brightness=-0.05" if s.get("end") else "")+f",ass={ap}"+(f",fade=t=out:st={d-0.6}:d=0.6" if s.get("end") else "")+",format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-threads","2","-ss",str(s["a"]),"-t",f"{d*s['sp']+.2:.3f}","-i",src(s["c"]),"-vf",f,"-an","-frames:v",str(n),"-c:v","libx264","-preset","fast","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",f"{O}{i:02d}.mp4"],check=True); print(R,i,s["c"],flush=True)
def join():
    N=sum(s["n"] for s in S)*1600; w=wave.open(f"{B}{REELS[R]['mu']}.wav"); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    o=np.zeros((N,2),np.float32); k=min(N,len(m)); o[:k]=m[:k]*10**(REELS[R]["gain"]/20); p=0
    for s in S:
        L=s["n"]*1600
        if s.get("amb"):   # soft real room sound (paper, tape, powder)
            x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(L/48000),"-i",src(s["c"]),"-vn","-af","highpass=f=110,loudnorm=I=-30:TP=-6","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:L].copy()
            e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/4800)[:,None]; o[p:p+len(x)]+=x*e
        p+=L
    F=24000; o[-F:]*=np.linspace(1,0,F,dtype=np.float32)[:,None]; o.astype(np.float32).tofile(O+"a.f32")
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr; I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1])
    open(O+"l.txt","w").write("".join(f"file '{O}{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",O+"l.txt","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-map","0:v","-map","1:a","-c:v","copy","-af",f"volume={-15-I:.2f}dB,alimiter=limit=0.7:level=0:attack=2:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{B}{R}.mp4"],check=True)
    print(R,"expect",N//1600,subprocess.run(["ffprobe","-v","error","-count_packets","-show_entries","stream=codec_name,nb_read_packets,duration:format=size","-of","csv=p=0",f"{B}{R}.mp4"],capture_output=True,text=True).stdout.split())
if sys.argv[2:]==["join"]: join()
else: [seg(int(i)) for i in (sys.argv[2:] or range(len(S)))]
