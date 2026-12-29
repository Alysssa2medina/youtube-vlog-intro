# Night Shift vlog cut list.
# A: one upright clip, square, on a soft blurred copy of itself (cy = centre height of the square)
# C: zoomed to fill the wide screen (cy)     T: three upright clips side by side
# sp = speed, say = her words, nar = on-screen story line, tag = corner label, mu = music from here on
def A(c,a,b,cy=.5,**k): return dict(k="A",c=[(c,a)],a=a,b=b,cy=cy,**k)
def C(c,a,b,cy=.5,**k): return dict(k="C",c=[(c,a)],a=a,b=b,cy=cy,**k)
def T(d,*c,sp=1,**k): return dict(k="T",c=list(c),a=c[0][1],b=c[0][1]+d*sp,sp=sp,**k)
SEG=[
# teaser
A("9877",4.45,8.75,.34,mu="deck",say=[(4.6,"I have two that are sleeping,"),(6.6,"and one that's a really good actor.")]),
T(3.0,("9898",10.6),("9884",50),("9903",24.2),sp=1.6,nar="3 kids. 1 mom. 1 *very* long night."),
A("9889",0,3.2,.36,tag="4:13 AM",nar2="Still *not done.*"),
# --- channel intro goes here (INTRO_AT) ---
C("9870",0,4.2,.5,mu="silent",mute=1,big=("The Night Shift","Christmas Eve, after the kids go to bed")),
C("9870",4.2,8.4,.52,mute=1,tag="1:41 AM",nar="So much still to *wrap.*"),
A("9872",0,5.55,.34,tag="3:29 AM",say=[(0,"Come with me to wrap presents"),(1.35,"for Noah, Avah and Damien"),(2.9,"while everybody in the house is asleep.")]),
A("9877",0,8.75,.34,say=[(0,"Noah and Damien..."),(2.15,"Avah and Damien are asleep."),(4.6,"I have two that are sleeping,"),(6.6,"and one that's a really good actor.")]),
T(5.0,("9873",.2),("9874",0),("9880",0),mu="deck",sp=.72,nar="The supplies. The mess. The *mission.*"),
A("9876",0,4.6,.52,loud=1),
A("9879",.4,3.3,.45,loud=1,say=[(.6,"Nothing is louder than...")]),
A("9879",3.7,10.9,.5,loud=1,say=[(3.9,"Nothing is louder than"),(5.0,"wrapping after midnight.")]),
A("9878",5.5,17.5,.62,sp=2.2,br=1,loud=1),
A("9878",19.2,25.4,.62,br=1,say=[(19.4,"The best thing you can get from Dollar Tree:"),(22.5,"a wrapping paper cutter.")]),
C("9881",0,3.9,.42,nar="Do *not* look at my floor."),
C("9882",.2,3.2,.5),
C("9883",0,2.25,.52,loud=1),
T(6.4,("9884",4),("9884",19),("9884",30),mu="jingle",sp=1.7,tag="Noah's pile"),
A("9884",40.5,52,.5,sp=2.2),
A("9884",58,67.5,.5,sp=2),
A("9885",2,8,.45,sp=1.6,loud=1),
A("9885",11.5,16.8,.45,sp=1.5),
A("9886",.3,8.6,.45,sp=2),
C("9887",0,2.8,.55),
A("9888",1.0,8.1,.5,say=[(1.3,"Noah is done."),(5.2,"Next is gonna be Avah.")]),
A("9889",0,3.2,.36,mu=None,tag="4:13 AM",loud=1),
A("9890",0,6.7,.42,mu="deck",sp=1.3,tag="Damien's pile",nar="Forky made the *list.*"),
C("9891",0,8.0,.52,sp=1.5),
A("9892",0,4.0,.5,mu="jingle",tag="4:14 AM|Avah's turn",loud=1),
A("9893",0,6.4,.5,sp=1.5),
T(3.9,("9894",0),("9895",.3),("9896",.4),low=2),
A("9897",0,5.25,.5,mu="bells",tag="5:58 AM",nar="How is it almost *6?*"),
A("9898",0,17.4,.5,sp=2.6),
T(6.6,("9899",0),("9899",14),("9899",30),sp=2),
A("9899",43.5,55,.5,sp=2.4),
A("9899",56,65.4,.5,sp=2.2),
A("9900",.7,3.9,.45,duck=1,say=[(1.0,"So many things.")]),
A("9900",5.7,13.0,.5,duck=1,say=[(6.0,"Dang it, Chanel!"),(8.85,"I try to do little bows"),(11.5,"with her little shirts.")]),
A("9900",16.6,23.5,.5,duck=1,say=[(16.8,"Her little Ed Hardy shirts."),(22.1,"Cute.")]),
A("9902",3,19.5,.5,sp=3),
A("9903",1.8,14.5,.5,mu="jingle",sp=2.2,tag="Avah's stocking",loud=1),
A("9903",22,30.5,.5,sp=2,loud=1),
T(4.8,("9905",0),("9906",3.0),("9906",12.0),sp=1.3,nar="Bows on. Tags on. *Almost there.*"),
C("9904",3,13,.45,sp=1.7),
A("9910",0,5.4,.5,mu="deck",tag="6:24 AM",nar="One *last* job..."),
A("9911",2,15.1,.5,sp=2.3,loud=1),
T(5.0,("9912",0),("9913",1.5),("9911",6),sp=1.4),
A("9913",8.0,10.45,.6,nar="Santa was *here.*"),
C("9914",1.0,7.5,.5,mu="silent"),
C("9914",7.5,15.0,.5,nar="They'll tear through this in *four minutes.*"),
C("9914",15.0,22.0,.5,nar="They won't notice the *corners.*"),
A("9914",22.0,31.3,.5,sp=1.3,nar="They'll never know what time I *went to bed.*"),
dict(k="P",c=[],a=0,b=7.5,nar="That's okay. I got to see it *first.*"),
A("9916",0,3.8,.5,nar="6:36 AM. *Night shift* over."),
dict(k="E",c=[],a=0,b=6.0),
]
for s in SEG: s.setdefault("sp",1); s["n"]=round((s["b"]-s["a"])/s["sp"]*30)
INTRO_AT=3
