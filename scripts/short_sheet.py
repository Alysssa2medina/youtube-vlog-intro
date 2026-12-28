import subprocess,sys
from paths import R as _R; R=_R+"raw/IMG_"
C=[("6772",2.4,6.0),("6772",7.1,11.0),("6773",7.9,10.2),("6773",33.6,38.0),("6773",49.6,51.2),("6773",81.6,89.6),("6779",39.4,45.4),("6789",2.45,4.5),("6789",5.65,8.3),("6797",11,15.3),("6839",17.65,19.75),("6832",18.5,25.4),("6834",0,4.6),("6847",12.9,18.4),("6843",12.6,21.4),("6821",20.6,28)]
ps=[]
for i,(c,a,b) in enumerate(C):
    ps.append(subprocess.Popen(["ffmpeg","-v","error","-y","-ss",str(a),"-t",str(b-a),"-i",R+c+".MOV","-vf",f"fps=6/{b-a},scale=384:216:force_original_aspect_ratio=increase,crop=384:216,drawgrid=w=38.4:h=216:t=1:c=yellow@.5,drawtext=text='{c} %{{pts\\:flt\\:{a}}}':fontcolor=lime:fontsize=18:x=3:y=3,tile=6x1","-frames:v","1",f"r{i:02d}.jpg"]))
    if len(ps)==4: [p.wait() for p in ps]; ps=[]
[p.wait() for p in ps]
subprocess.run("ffmpeg -v error -y -i r%02d.jpg -vf tile=1x8 A%d.jpg",shell=True)
