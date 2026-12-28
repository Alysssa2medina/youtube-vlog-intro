import sys,json,os,sherpa_onnx as s,soundfile as sf,numpy as np
from paths import MODELS as M; p=M+"sherpa-onnx-nemo-parakeet-tdt-0.6b-v2-int8/"
r=s.OfflineRecognizer.from_transducer(encoder=p+"encoder.int8.onnx",decoder=p+"decoder.int8.onnx",joiner=p+"joiner.int8.onnx",tokens=p+"tokens.txt",num_threads=4,model_type="nemo_transducer")
os.makedirs("tx",exist_ok=True)
for w in sorted(os.listdir("wav")):
    o="tx/"+w[:-4]+".json"
    if os.path.exists(o): continue
    a,sr=sf.read("wav/"+w,dtype="float32"); segs=[]; L=25*sr; i=0
    while i<len(a):
        j=min(i+L,len(a))
        if j<len(a):  # cut at quietest spot of last 5s
            e=[(float(np.sqrt((a[k:k+1600]**2).mean())),k) for k in range(j-5*sr,j,1600)]; j=min(e)[1]+800
        x=a[i:j]
        if len(x)>3200:
            st=r.create_stream(); st.accept_waveform(sr,x); r.decode_stream(st); q=st.result
            segs.append([[t,round(i/sr+z,2)] for t,z in zip(q.tokens,q.timestamps)])
        i=j
    json.dump(segs,open(o,"w"))
    out=[];cur=None
    for sg in segs:
        for t,z in sg:
            if cur is None or z-cur[2]>1.2: cur=[z,"",z]; out.append(cur)
            cur[1]+=t; cur[2]=z
    print("##",w[:-4],round(len(a)/sr,1),"s"," | ".join(f"[{c[0]:.0f}]{c[1].strip()}" for c in out),flush=True)
