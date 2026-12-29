# Original upbeat track, 120 bpm (one beat = half a second). python3 pop.py OUT.wav BEATS LAST_HIT_BEAT
import sys,subprocess,mido
out,beats,last=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]); SF="/usr/share/sounds/sf2/FluidR3_GM.sf2"
CH=[(48,60,64,67),(43,59,62,67),(45,60,64,69),(41,60,65,69)]; TUNE=[(76,79,84,79),(74,79,83,79),(72,76,81,76),(72,77,81,84)]
ev=[(0,0,c,"p",g,0) for c,g in((0,0),(1,33),(2,11),(3,48))]
def n(t,d,c,k,v): ev.append((t,2,c,"on",k,v)); ev.append((t+d,1,c,"off",k,0))
for b in range(last):
    c=CH[(b//4)%4]; m=TUNE[(b//4)%4]
    for o in((0,.5) if b%2==0 else (.5,)):
        for k in c[1:]: n(b+o,.4,0,k,82 if o==0 else 66)
    n(b,.45,1,c[0],96); n(b+.5,.4,1,c[0]+(12 if b%2 else 0),80)
    if b>=4: n(b,.5,2,m[b%4],84); n(b+.5,.45,2,m[(b+2)%4]-(12 if b%2 else 0),64)
    n(b,.2,9,36,100 if b%2==0 else 70)
    if b%2: n(b,.2,9,39,92)
    for o in(0,.5): n(b+o,.1,9,42,58 if o else 44)
    if b%8==0 and b: n(b,1,9,49,70)
for k in(36,48,60,64,67,72): n(last,beats-last,0,k,96); n(last,beats-last,3,k,70)
n(last,1,9,49,96); n(last,.3,9,36,110)
for i,k in enumerate((76,79,84,88)): n(last+i*.5,2,2,k,84)
ev.sort(key=lambda e:(e[0],e[1])); m=mido.MidiFile(ticks_per_beat=480); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage("set_tempo",tempo=500000)); p=0
for x,_,c,k,a,v in ev:
    g=mido.Message("program_change",channel=c,program=a) if k=="p" else mido.Message("note_"+k,channel=c,note=a,velocity=v); q=round(x*480); g.time=q-p; p=q; t.append(g)
m.save(out[:-3]+"mid"); subprocess.run(["fluidsynth","-ni","-q","-g","0.6","-r","48000","-F",out,SF,out[:-3]+"mid"],check=True,stdout=subprocess.DEVNULL)
