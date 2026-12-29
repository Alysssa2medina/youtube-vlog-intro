# Short reels with words on screen (1080x1920). python3 reels.py recap|night [shot numbers | join]
# Work folder: $REEL_WORK (n/ = prepared clips, *.wav = music). Finished file: $REEL_WORK/<name>.mp4
import sys,os,subprocess,re,wave,numpy as np
B=os.environ["REEL_WORK"].rstrip("/")+"/"; R=sys.argv[1]; O=f"{B}{R}/"; os.makedirs(O,exist_ok=True)
def g(c,a,d,sp=1,**k): return dict(c=c,a=a,n=round(d*30),sp=sp,**k)   # clip, start, seconds on screen, speed
# st: "bold" = big slanted title, "|" then a thin line under it.  "serif" = magazine style, *word* = italic
REELS=dict(
recap=dict(mu=None,gain=0,st="bold",S=[
 g("A36",0,3,1,y=1500,t="Dear 2026,\\NThank You|love, a single mom of three"),
 g("kiss",0,1.2,.6,y=1620,t="For the Night\\NI Was Just Me|no snacks, no homework, no bedtime"),
 g("lights",0,2.05,1,y=1620,t="For the Night\\NI Was Just Me|no snacks, no homework, no bedtime"),
 g("fire",0,1.9,1,y=1620,t="For the Night\\NI Was Just Me|no snacks, no homework, no bedtime"),
 g("box",.3,2,1,y=1560,t="For Every\\NSilly Elf Face|I'd make them all over again"),
 g("9889",.4,2,1,y=1430,t="For the 4 AMs\\NI Got Through|nobody clapped, I did it anyway"),
 g("9914",15.5,2,2.2,y=1430,t="For the Magic\\NWe Made|and the mess that came with it"),
 g("game",.1,2.4,1,y=1500,t="For One More\\NRound|and a very loud living room"),
 g("B37",.05,2.9,1,y=1690,fs=128,t="2027, I'm Ready|37 and nowhere near done"),
]),
night=dict(mu=None,gain=5,st="serif",S=[
 g("9872",0,5.5,1,t="Nobody saw me at\\N*3:29* in the *morning.*"),
 g("9884",19,2.6,1,t="One more box.\\NOne more *bow.*"),
 g("9881",.4,2.5,1,t="Nobody saw the\\N*beautiful* mess."),
 g("9889",.3,2.5,1,t="Or me, still up\\Nat *4:13.*"),
 g("9911",4.6,2.8,1,t="For the kids who\\Nstill *believe.*"),
 g("9914",8.5,6.4,2.1,t="But I got to\\Nsee it *first.*"),
 g("9916",1.2,2.4,1,t="6:36 AM.\\N*Night shift* over."),
 g("9914",25,3.4,1.3,end=1,t="Send this to the mom\\Nwho *never clocks out.*"),
]),
b37=dict(mu=None,gain=0,st="bold",S=[
 g("bd1",0,4.45,1,y=1600,fs=156,t="37.\\NSingle Mom of 3|come celebrate with me"),
 g("bd2",0,2.6,1,y=1600,fs=156,t="Still Tying My\\NOwn Balloons|single mom skills"),
 g("bd6",.9,2.4,1,y=1600,fs=156,t="Still Dancing\\NThrough It|boxes on the floor and all"),
 g("bd4",0,1.9,1,y=1600,fs=156,t="Still Got\\NMy People|the tall ones do the ceiling"),
 g("bd5",.45,2.0,1,y=1600,fs=156,t="Still Getting\\NMy Flowers|and the champagne"),
 g("bd5",2.6,2.75,1,y=1600,fs=156,end=1,t="Just Getting\\NStarted|37 looks good from here"),
]),
xlong=dict(mu=None,gain=0,st="bold",S=[
 g("c_man",.1,1.95,1,t="",top="Christmas Day|with us four",say=[(.2,"It's a man!")]),
 g("c_man",5.3,2.2,1,t="",top="Christmas Day|with us four",say=[(.1,"That's a man"),(.62,"that doesn't talk back!")]),
 g("c_foot",.2,3.0,1,t="",say=[(.1,"What is that?"),(1.0,"Do you see"),(1.45,"Santa's footprints?")]),
 g("c_pile",.6,2.4,1,y=1600,fs=156,t="Santa Came|while everybody was asleep"),
 g("c_merry",0,3.4,1,y=1600,fs=156,t="Good Morning|robes and pajamas"),
 g("c_santa",.6,5.6,1,t="",say=[(.4,"Did you see what"),(1.0,"he brought you?"),(4.1,"Wow, all your presents!")]),
 g("c_forky",.3,2.1,1,y=1600,fs=156,t="He Found Forky|went straight to him"),
 g("c_mario",.2,4.4,1,y=1600,fs=156,t="Then Mario|and he was sold"),
 g("c_juicy",1.6,3.0,1,y=1600,fs=156,t="Her Juicy Set|exactly what she asked for"),
 g("c_dump",0,1.7,1,y=1600,fs=156,t="And a Dumpling|she was excited"),
 g("c_noah",.2,3.4,1,y=1600,fs=156,t="Noah's Turn|we're reusing that paper"),
 g("c_black",.1,3.9,1,t="",say=[(1.75,"More black."),(3.05,"More black jeans.")]),
 g("c_rib",.3,2.3,1,y=1600,fs=156,t="Then My Turn|the man in the box"),
 g("c_helpb",.2,3.9,1,y=1600,fs=156,t="I Had Help|a lot of help"),
 g("c_boxb",.2,2.8,1,t="",say=[(.2,"Or is it just a box?"),(1.4,"Are they trying"),(1.95,"to trick Mommy?")]),
 g("c_bagb",.3,3.2,1,y=1600,fs=156,t="Not a Man|a really cute lunch bag"),
 g("c_free",.1,4.4,1,t="",say=[(.1,"This is nice."),(1.6,"Thanks, guys.")]),
 g("c_thx",.1,2.6,1,y=1600,fs=156,t="I Love It|and I love them"),
 g("c_cheer",0,2.4,1,y=1600,fs=156,t="Then Nana's\\NHouse|same day, more people"),
 g("c_cup",.3,2.8,1,y=1600,fs=156,t="The Cup Game|everybody yelling"),
 g("c_noahcup",0,3.4,1,t="",say=[(.15,"Watch Noah get it.")]),
 g("c_avah",.6,3.0,1,y=1600,fs=156,t="Avah's Up|no pressure"),
 g("c_bounce",.2,5.6,1,t="",say=[(.1,"Try to throw it in here."),(2.0,"Bounce it!"),(2.8,"Bounce it in here!"),(5.0,"Good job!")]),
 g("c_pick",0,3.4,1,y=1600,fs=156,t="Pick a Cup|everybody had an opinion"),
 g("c_good",.4,2.6,1,y=1600,fs=156,t="Pick a Cup|everybody had an opinion"),
 g("c_dame",.1,4.0,1,y=1600,fs=156,t="Damien's Pick|and he won"),
 g("c_yay",.5,3.9,1,y=1600,fs=156,end=1,t="Merry Christmas|love, us four"),
]),
xmas=dict(mu=None,gain=0,st="bold",S=[
 g("c_man",.1,1.95,1,t="",top="Christmas Day|with us four",say=[(.2,"It's a man!")]),
 g("c_man",5.3,2.2,1,t="",top="Christmas Day|with us four",say=[(.1,"That's a man"),(.62,"that doesn't talk back!")]),
 g("c_merry",0,3.4,1,y=1600,fs=156,t="First, Our House|robes and pajamas"),
 g("c_santa",.6,3.1,1,y=1600,fs=156,t="Santa Came|footprints and everything"),
 g("c_forky",.3,2.1,1,y=1600,fs=156,t="He Found Forky|went straight to him"),
 g("c_mario",2.2,2.4,1,y=1600,fs=156,t="Then Mario|and he was sold"),
 g("c_juicy",1.6,3.0,1,y=1600,fs=156,t="Her Juicy Set|exactly what she asked for"),
 g("c_cheer",0,2.2,1,y=1600,fs=156,t="Then Nana's\\NHouse|same day, more people"),
 g("c_cup",.3,2.4,1,y=1600,fs=156,t="One Table|everybody yelling"),
 g("c_good",.4,2.5,1,y=1600,fs=156,t="One Table|everybody yelling"),
 g("c_yay",.5,3.6,1,y=1600,fs=156,end=1,t="Merry Christmas|love, us four"),
]),
proud=dict(mu=None,gain=0,st="serif",S=[
 g("s_cut",.3,2.8,1,db=-9,t="To the *single mom*\\Nwho stayed up"),
 g("s_wrap",0,3.0,2.2,db=6,t="making Christmas\\Nhappen *on her own.*"),
 g("s_mess",.2,2.4,1,db=6,t="The mess nobody\\Nwill *ever* see."),
 g("s_bow",1.2,2.1,1,db=6,t="Every single *bow.*"),
 g("s_stock",.7,2.3,1,db=6,t="Every *little thing*\\Nin every stocking."),
 g("s_fork",.6,2.3,1,db=6,t="You thought of\\N*everything.*"),
 g("c_forky",.3,2.1,1,t="And they\\N*felt* it."),
 g("c_santa",3.5,2.9,1,t="I'm *proud* of you."),
 g("s_end",0,3.4,1,end=1,t="*Keep going.*"),
]),
pep=dict(mu=None,gain=0,st="bold",S=[
 g("pep",0,16.2,1,t="",top="Pep Talk|for the tired mom",say=[(.15,"You're a mom"),(.75,"and you're tired this week."),(1.95,"You're not lazy."),(2.85,"You just worked the"),(3.8,"Christmas night shift."),(4.95,"I don't know if you"),(5.4,"did the same, but"),(6.15,"I spent SIX HOURS"),(7.65,"wrapping these kids' gifts"),(9.35,"and I haven't had"),(10.1,"a full-time job"),(10.95,"in a few years."),(11.95,"So yeah, I'm exhausted."),(13.75,"Send this to a mom"),(14.85,"who can use a nap too.")]),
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
    def cap(a,b,yy,tag,x):   # a line that comes and goes
        tm=lambda v:f"0:00:{v:05.2f}"
        for z,o in((0,r"\1c&H000000&\3c&H000000&\bord6\blur14\1a&H40&\3a&H40&"),(1,"")): L.append(f"Dialogue: {z},{tm(a)},{tm(b)},T,,0,0,0,,{{\\pos(540,{yy+4*(1-z)}){tag}{o}}}{x}")
    u=s.get("say",[])
    for k,(a,x) in enumerate(u): cap(a,u[k+1][0] if k+1<len(u) else d,1430,r"\fnRBold\fsp-1\fs"+("112" if len(x)<20 else "100" if len(x)<24 else "88")+r"\fscx88\fscy88\t(0,90,\fscx100\fscy100)",x)
    if "top" in s: m,_,h=s["top"].partition("|"); cap(0,3.8,250,r"\fad(0,300)\fnRBold\fsp-7\fs190",m); cap(0,3.8,372,r"\fad(0,300)\fnRThin\fs78",h)
    rows=big.split("\\N") if big else []
    if REELS[R]["st"]=="bold":
        h=172*s.get("fs",204)/204 if len(rows)>1 else 172   # line height follows the letter size
        for k,x in enumerate(rows): ln(x,y-200+round(k*h),r"\fnRBold\fsp"+("-3" if s.get("fs") else "-8")+r"\fs"+str(s.get("fs",204)))
        if sub: ln(sub,y-200+round(len(rows)*h)-(48 if len(rows)>1 and h<172 else 55 if len(rows)>1 else 80),r"\fnRThin\fs78\fsp0")
    else:
        z=s.get("fs",146); old=S[i-1]["t"].split("\\N") if i else []
        for k,x in enumerate(rows):
            keep=fx; fx="" if k<len(old) and old[k]==x else fx   # a line already on screen stays put
            ln(re.sub(r"\*(.+?)\*",r"{\\fnRSerifIt}\1{\\fnRSerif}",x),y+round((k*122-61)*z/146),r"\fnRSerif\fs"+str(z)+r"\fsp-"+("4" if z>120 else "2")); fx=keep
    open(ap,"w",encoding="utf8").write(HEAD+"\n".join(L)+"\n")
    f=f"setpts=(PTS-STARTPTS)/{s['sp']},fps=30,scale=1080:1920:flags=lanczos,setsar=1,tpad=stop_mode=clone:stop_duration=1"+(",eq=brightness=-0.05" if s.get("end") else "")+f",ass={ap}:fontsdir={FONTS}"+(f",fade=t=out:st={d-0.6}:d=0.6" if s.get("end") else "")+",format=yuv420p"
    subprocess.run(["ffmpeg","-v","error","-threads","2","-ss",str(s["a"]),"-t",f"{d*s['sp']+.2:.3f}","-i",src(s["c"]),"-vf",f,"-an","-frames:v",str(n),"-c:v","libx264","-preset","fast","-crf","17","-maxrate","16M","-bufsize","32M","-pix_fmt","yuv420p","-profile:v","high","-g","30","-colorspace","bt709","-color_primaries","bt709","-color_trc","bt709","-video_track_timescale","30000","-y",f"{O}{i:02d}.mp4"],check=True); print(R,i,s["c"],flush=True)
def join():
    N=sum(s["n"] for s in S)*1600; mu=REELS[R]["mu"]; m=np.zeros((1,2),np.float32)   # mu=None: no music, sound effects only
    if mu: w=wave.open(f"{B}{mu}.wav"); m=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768
    o=np.zeros((N,2),np.float32); k=min(N,len(m)); o[:k]=m[:k]*10**(REELS[R]["gain"]/20); p=0
    for i_,s in enumerate(S):
        L=s["n"]*1600
        # every clip keeps its own real sound, evened out so quiet rooms stay quiet and talking is clear
        x=np.frombuffer(subprocess.run(["ffmpeg","-v","error","-ss",str(s["a"]),"-t",str(L/48000),"-i",src(s["c"]),"-vn","-af","highpass=f=90","-ac","2","-ar","48000","-f","f32le","-"],capture_output=True,check=True).stdout,np.float32).reshape(-1,2)[:L].copy()
        v=20*np.log10(np.sqrt((x**2).mean())+1e-6); x*=10**((np.clip((-17 if v>-36 else -33)-v,-12,24) if v>-62 else 10)/20+s.get("db",0)/20)
        e=np.minimum(1,np.minimum(np.arange(len(x)),np.arange(len(x))[::-1])/1900)[:,None]; o[p:p+len(x)]+=np.tanh(x*e); print(i_,s["c"],round(v),flush=True)
        p+=L
    dk=np.ones(N,np.float32); fx=np.zeros((N,2),np.float32)
    for name,at,db in REELS[R].get("fx",[]):   # sound effects: name, second, loudness. Music dips under them
        w=wave.open(f"{B}sfx/{name}.wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32)/32768*10**(db/20); q=int(at*48000); x=x[:N-q]; fx[q:q+len(x)]+=x
        if len(x)>20000: dk[q:q+len(x)]=.42 if name=="womp" else .6
    h=2400; c=np.cumsum(np.pad(dk,(h,h),mode="edge"),dtype=np.float64); dk=((c[2*h:]-c[:-2*h])/(2*h))[:N].astype(np.float32); o=o*dk[:,None]+fx
    F=24000 if S[-1].get("end") else 3000; o[-F:]*=np.linspace(1,0,F,dtype=np.float32)[:,None]; o.astype(np.float32).tofile(O+"a.f32")
    r=subprocess.run(["ffmpeg","-v","info","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-af","ebur128","-f","null","-"],capture_output=True,text=True).stderr; I=float(re.findall(r"I:\s+(-?[\d.]+) LUFS",r)[-1]); G=-15-I if mu else -3-20*np.log10(np.abs(o).max())
    open(O+"l.txt","w").write("".join(f"file '{O}{i:02d}.mp4'\n" for i in range(len(S))))
    subprocess.run(["ffmpeg","-v","error","-y","-f","concat","-safe","0","-i",O+"l.txt","-f","f32le","-ar","48000","-ac","2","-i",O+"a.f32","-map","0:v","-map","1:a","-c:v","copy","-af",f"volume={G:.2f}dB,alimiter=limit=0.7:level=0:attack=2:release=60","-c:a","aac","-b:a","192k","-movflags","+faststart",f"{B}{R}.mp4"],check=True)
    print(R,"expect",N//1600,subprocess.run(["ffprobe","-v","error","-count_packets","-show_entries","stream=codec_name,nb_read_packets,duration:format=size","-of","csv=p=0",f"{B}{R}.mp4"],capture_output=True,text=True).stdout.split())
if sys.argv[2:]==["join"]: join()
else: [seg(int(i)) for i in (sys.argv[2:] or range(len(S)))]
