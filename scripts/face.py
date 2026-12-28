import os
os.environ.setdefault('GLOG_minloglevel','3')
import numpy as np, cv2
cv2.setNumThreads(1)
import mediapipe as mp
from mediapipe.tasks.python import vision, BaseOptions
from paths import MODELS
class Face:
    def __init__(s,pick="largest"):
        o=vision.FaceLandmarkerOptions(base_options=BaseOptions(model_asset_path=MODELS+"fl.task"),running_mode=vision.RunningMode.IMAGE,num_faces=4,min_face_detection_confidence=0.4)
        s.d=vision.FaceLandmarker.create_from_options(o); s.pick=pick; s.prev=None; s.miss=0
    def find(s,f):
        h,w=f.shape[:2]; sc=640/max(h,w); g=cv2.resize(f,None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA)
        r=s.d.detect(mp.Image(image_format=mp.ImageFormat.SRGB,data=cv2.cvtColor(g,cv2.COLOR_BGR2RGB)))
        L=[np.array([[p.x*w,p.y*h] for p in q],np.float32) for q in r.face_landmarks]
        if not L: return None
        ht=[np.linalg.norm(q[10]-q[152]) for q in L]
        if s.pick=="largest": i=int(np.argmax(ht))
        elif s.pick=="right": i=int(np.argmax([q[:,0].mean()+0.5*t for q,t in zip(L,ht)]))
        elif s.pick=="left": i=int(np.argmin([q[:,0].mean()-0.5*t for q,t in zip(L,ht)]))
        if s.prev is not None and s.miss<10:   # stay on same person
            c=s.prev.mean(0); dd=[np.linalg.norm(q.mean(0)-c) for q in L]; j=int(np.argmin(dd))
            if dd[j]<0.6*ht[j]: i=j
        return L[i]
try: from skin import Skin as _Filter      # optional local add-on: a filter applied to each frame
except ImportError: _Filter=None
def frame_filter(pick):
    return _Filter(pick=pick) if _Filter else (lambda f: f)
