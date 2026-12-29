# Funny sound effects, made from scratch (free sound font + maths). python3 sfx.py OUTDIR
import sys,os,subprocess,wave,mido,numpy as np
O=sys.argv[1]; os.makedirs(O,exist_ok=True); SF="/usr/share/sounds/sf2/FluidR3_GM.sf2"; SR=48000; rng=np.random.default_rng(7)
def save(name,x,peak=.8):
    x=np.asarray(x,np.float32); x=x if x.ndim==2 else np.repeat(x[:,None],2,1); x=x/np.abs(x).max()*peak; f=int(.02*SR); x[-f:]*=np.linspace(1,0,f)[:,None]
    w=wave.open(f"{O}/{name}.wav","wb"); w.setnchannels(2); w.setsampwidth(2); w.setframerate(SR); w.writeframes((x*32767).astype(np.int16).tobytes()); w.close(); print(name,round(len(x)/SR,2))
def midi(name,prog,notes,dur,bends=(),drum=False):   # notes: start, length, key, loudness (seconds)
    c=9 if drum else 0; ev=[(0,0,mido.Message("program_change",channel=c,program=prog)),(0,0,mido.Message("control_change",channel=c,control=101,value=0)),(0,0,mido.Message("control_change",channel=c,control=100,value=0)),(0,0,mido.Message("control_change",channel=c,control=6,value=12))]
    for a,d,k,v in notes: ev+=[(a,2,mido.Message("note_on",channel=c,note=k,velocity=v)),(a+d,1,mido.Message("note_off",channel=c,note=k))]
    for a,b in bends: ev.append((a,1,mido.Message("pitchwheel",channel=c,pitch=int(max(-8192,min(8191,b/12*8191))))))
    ev.sort(key=lambda e:(e[0],e[1])); m=mido.MidiFile(ticks_per_beat=1000); t=mido.MidiTrack(); m.tracks.append(t); t.append(mido.MetaMessage("set_tempo",tempo=1000000)); p=0
    for a,_,g in ev: q=round(a*1000); g.time=q-p; p=q; t.append(g)
    f=f"{O}/{name}"; m.save(f+".mid"); subprocess.run(["fluidsynth","-ni","-q","-g","0.8","-r",str(SR),"-F",f+".wav",SF,f+".mid"],check=True,stdout=subprocess.DEVNULL); os.remove(f+".mid")
    w=wave.open(f+".wav"); x=np.frombuffer(w.readframes(w.getnframes()),np.int16).reshape(-1,2).astype(np.float32); w.close(); save(name,x[:int(dur*SR)])
T=lambda d:np.arange(int(d*SR))/SR
def sweep(f): return np.sin(2*np.pi*np.cumsum(f)/SR)
t=T(.12); save("pop",sweep(300+900*(t/.12)**.5)*np.exp(-t*28))
t=T(.75); save("boing",(sweep(170+130*t/.75+70*np.exp(-t*3)*np.sin(2*np.pi*13*t))+.5*sweep(340+260*t/.75+140*np.exp(-t*3)*np.sin(2*np.pi*13*t)))*np.exp(-t*4.2))
t=T(.45); n=np.convolve(rng.normal(size=len(t)),np.ones(14)/14,"same"); save("whoosh",n*np.sin(np.pi*t/.45)**2)
t=T(.7); save("slideup",sweep(500+1300*(t/.7)**1.4+18*np.sin(2*np.pi*7*t))*np.minimum(1,t/.03)*(1-t/.75))
t=T(.7); save("slidedown",sweep(1700-1250*(t/.7)**.8+18*np.sin(2*np.pi*7*t))*np.minimum(1,t/.03)*(1-t/.75))
t=T(2.4); save("crickets",np.sin(2*np.pi*4300*t)*np.clip(np.sin(2*np.pi*32*t),0,1)*((t%.8)<.34)*np.minimum(1,t/.1))
t=T(1.0); save("alarm",np.sign(np.sin(2*np.pi*1050*t))*.5*((t%.5)<.36)*((t%.12)<.065))
# record scratch: noise + tone moved back and forth like a record under a hand
t=T(.55); v=np.concatenate([np.linspace(1,2.6,int(.16*SR)),np.linspace(-2.4,-.8,int(.15*SR)),np.linspace(1.6,0,len(t)-int(.16*SR)-int(.15*SR))]); src=np.convolve(rng.normal(size=SR),np.ones(5)/5,"same")+.6*np.sign(np.sin(2*np.pi*420*np.arange(SR)/SR)); pos=np.abs(np.cumsum(v*1.0)).astype(int)%SR; save("scratch",src[pos]*np.minimum(1,np.abs(v)))
midi("womp",57,[(0,.3,58,105),(.34,.3,57,105),(.68,.3,56,105),(1.02,.75,55,115)],1.95,[(1.1+i*.03,-.0-1.6*i/20+.5*np.sin(i*1.4)) for i in range(20)])
midi("sparkle",10,[(i*.055,.5,k,95-i*2) for i,k in enumerate((72,76,79,84,88,91,96,100,103,108))],1.7)
midi("cheer",126,[(0,1.7,60,120),(0,1.7,67,110)],2.0)
midi("rimshot",0,[(0,.1,45,115),(.16,.1,41,118),(.38,.6,38,120),(.38,.9,49,118)],1.4,drum=True)
midi("tada",61,[(0,.14,k,105) for k in(60,64,67,72)]+[(.2,.8,k,118) for k in(60,64,67,72,76)],1.3)
midi("tiptoe",45,[(i*.3,.2,k,110) for i,k in enumerate((48,55,51,58,54,61,60))],2.3)
