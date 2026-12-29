# Own arrangements of public-domain carols, played with a free (MIT) sound font. python3 music.py OUTDIR
import sys,subprocess,os,mido
O=sys.argv[1]; os.makedirs(O,exist_ok=True); SF="/usr/share/sounds/sf2/FluidR3_GM.sf2"
N={k:i for i,k in enumerate("C C# D D# E F F# G G# A A# B".split())}
def p(s): s=s.replace("Bb","A#").replace("Eb","D#"); return N[s[:-1]]+12*(int(s[-1])+1)
def seq(t):
    o=[];x=0
    for w in t.replace("|"," ").split():
        a,d=w.split(":"); d=float(d)
        if a!="r": o.append((x,d,p(a)))
        x+=d
    return o,x
CH=dict(C=(48,52,55),F=(53,57,60),G=(55,59,62),D=(50,54,57),Am=(57,60,64),Gm=(55,58,62),Eb=(51,55,58),Cm=(48,51,55),Dm=(50,53,57))
def make(name,bpm,tracks,progs,rev=1.0):
    m=mido.MidiFile(ticks_per_beat=480); tr=mido.MidiTrack(); m.tracks.append(tr); tr.append(mido.MetaMessage("set_tempo",tempo=mido.bpm2tempo(bpm))); ev=[]
    for ch,(pr,vol) in enumerate(progs):
        ev.append((0,0,mido.Message("program_change",channel=ch,program=pr))); ev.append((0,0,mido.Message("control_change",channel=ch,control=91,value=80)))
        for x,d,n in tracks[ch]:
            v=max(1,min(127,vol+(6 if x%1==0 else 0))); ev.append((x,2,mido.Message("note_on",channel=ch,note=n,velocity=v))); ev.append((x+d*.97,1,mido.Message("note_off",channel=ch,note=n)))
    ev.sort(key=lambda e:(e[0],e[1])); last=0
    for t,_,g in ev: k=round(t*480); g.time=k-last; last=k; tr.append(g)
    f=f"{O}/{name}.mid"; m.save(f); subprocess.run(["fluidsynth","-ni","-q","-g","0.6","-r","48000","-F",f"{O}/{name}.wav",SF,f],check=True,stdout=subprocess.DEVNULL)
def arp(ch,bar,pat,up=12): # pat: (beat offset, dur, chord tone)
    return [(i*bar+o,d,CH[c][k%3]+12*(k//3)+up-12) for i,c in enumerate(ch) for o,d,k in pat]
def shift(l,x=0,n=0): return [(a+x,d,q+n) for a,d,q in l]
# Silent Night
mel,L=seq("G4:1.5 A4:.5 G4:1 E4:3 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 B4:3 C5:2 C5:1 G4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 A4:2 A4:1 C5:1.5 B4:.5 A4:1 G4:1.5 A4:.5 G4:1 E4:3 D5:2 D5:1 F5:1.5 D5:.5 B4:1 C5:3 E5:3 C5:1.5 G4:.5 E4:1 G4:1.5 F4:.5 D4:1 C4:6")
ch="C C C C G G C C F F C C F F C C G G C C C G C C".split(); assert L==72
a=arp(ch,3,[(0,3,0),(.5,2,2),(1,2,3),(1.5,1.5,4),(2,1,3),(2.5,.5,2)])
make("silent",84,[shift(mel,0,12)+shift(mel,72,12),a+shift(a,72),[(i*3+j*72,3,CH[c][k]) for j in(0,1) for i,c in enumerate(ch) for k in range(3)]],[(10,92),(0,50),(48,38)])
# Deck the Halls (light, sneaky)
A="G5:1.5 F5:.5 E5:1 D5:1 C5:1 D5:1 E5:1 C5:1 D5:.5 E5:.5 F5:.5 D5:.5 E5:1.5 D5:.5 C5:1 B4:1 C5:2 "
mel,L=seq(A+A+"D5:1.5 E5:.5 F5:1 D5:1 E5:1.5 F5:.5 G5:1 D5:1 E5:.5 F#5:.5 G5:1 A5:.5 B5:.5 C6:1 B5:1 A5:1 G5:2 G5:1.5 F5:.5 E5:1 D5:1 C5:1 D5:1 E5:1 C5:1 A5:.5 A5:.5 A5:.5 A5:.5 G5:1.5 F5:.5 E5:1 D5:1 C5:2"); assert L==64
ch=("C C C C G C G C "*2+"G G C G C G D G C C C C F C G C").split()
b=arp(ch,2,[(0,.5,0),(1,.5,2)],12); c=arp(ch,2,[(.5,.4,1),(.5,.4,2),(1.5,.4,1),(1.5,.4,3)],24)
two=lambda l:l+shift(l,64)
make("deck",138,[two(shift(mel,0,0)),two(b),two(c),shift(mel,64,12)],[(45,100),(45,82),(45,60),(9,58)])
# Jingle Bells
V="G4:1 E5:1 D5:1 C5:1 G4:3 G4:.5 G4:.5 G4:1 E5:1 D5:1 C5:1 A4:4 A4:1 F5:1 E5:1 D5:1 B4:4 G5:1 G5:1 F5:1 D5:1 E5:4 G4:1 E5:1 D5:1 C5:1 G4:4 G4:1 E5:1 D5:1 C5:1 A4:3 A4:1 A4:1 F5:1 E5:1 D5:1 G5:1 G5:1 G5:1 G5:1 A5:1 G5:1 F5:1 D5:1 C5:2 G5:2 "
R="E5:1 E5:1 E5:2 E5:1 E5:1 E5:2 E5:1 G5:1 C5:1.5 D5:.5 E5:4 F5:1 F5:1 F5:1.5 F5:.5 F5:1 E5:1 E5:1 E5:.5 E5:.5 "
mel,L=seq(V+R+"E5:1 D5:1 D5:1 E5:1 D5:2 G5:2 "+R+"G5:1 G5:1 F5:1 D5:1 C5:4"); assert L==128
ch="C C C F F G G C C C C F F G G C C C C C F C D G C C C C F C G C".split()
b=arp(ch,4,[(0,.8,0),(1,.4,4),(2,.8,2),(3,.4,4)],12); c=arp(ch,4,[(1,.35,2),(1,.35,3),(3,.35,2),(3,.35,3)],24)
make("jingle",176,[mel,b,c,shift(mel,0,12)],[(11,96),(45,86),(45,62),(9,40)])
# Carol of the Bells (ostinato build)
bar=[(0,1,70),(1,.5,69),(1.5,.5,70),(2,1,67)]; o=[(i*3+x,d,n+(12 if i>=8 else 0)) for i in range(32) for x,d,n in bar]
low=[(i*3+x,d,n) for i in range(16,32) for x,d,n in bar]; bs=[55,53,51,50]; bass=[(i*3,3,bs[i%4]-(12 if i>=16 else 0)) for i in range(4,32)]
pad=[(i*3+k*1.0,.9,n) for i in range(8,32) for k in range(3) for n in ([55,58,62],[53,58,62],[51,55,58],[50,55,58])[i%4]]
make("bells",168,[o,low,bass,pad],[(9,84),(10,74),(42,84),(45,66)])
print(*[f for f in sorted(os.listdir(O))])
