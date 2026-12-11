import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
G4="/home/user/clients/gunja4/"; G3="/home/user/clients/gunja3/"
VID=(1477,115,715,1339); PIP=(2197,1256,338,190)
def head(k,name): return [("Kick",k,540,250,0,None),("Lbl",name,540,425,0,None)]
SEG=[
 dict(kind="full",f=G4+"t_260605c.mov",st=7.2,d=3.2,sp=1.0,feed=(90,240,740,1320),
      texts=[("Kick","INSIDE A LIVE SESSION · GUNJA",540,250,0,None),("Lbl","FIRST, "+Y+"THE PLAN",540,410,0,None)]),
 dict(kind="full",f=G4+"t_260605a.mov",st=13.3,d=4.4,sp=1.3,feed=(1477,640,715,760),pip=PIP,pipw=210,
      pre="delogo=x=2010:y=1140:w=34:h=44",pipxy=(20,680),lab=(20,820,"an7"),
      texts=head("A · 3 SETS · 10–15 REPS","SMITH MACHINE\\N"+Y+"HIP THRUST")),
 dict(kind="full",f=G3+"s_260605b.mov",st=3.5,d=10.5,sp=1.5,feed=VID,pip=PIP,pipw=210,
      pre="delogo=x=1992:y=1110:w=32:h=44",pipxy=(663,585),lab=(885,725,"an9"),
      texts=head("B · 3 SETS · 6–8 REPS","BULGARIAN\\N"+Y+"SPLIT SQUAT")),
 dict(kind="full",f=G4+"t_260605c.mov",st=7.0,d=11.2,sp=1.6,feed=VID,pip=PIP,pipw=210,
      pre="delogo=x=1984:y=1164:w=34:h=46",pipxy=(663,585),lab=(885,725,"an9"),
      texts=head("D · 3 SETS · 8–12 REPS","DB "+Y+"RDL")),
 dict(kind="end",f=G4+"t_260605c.mov",st=17.5,d=3.2,sp=1.0,feed=VID,
      texts=[("Kick","EVERY REP · WATCHED LIVE",540,300,0,None),("Hook","YOUR PLAN\\N"+Y+"YOUR COACH",540,470,0,None),
             ("Sub","COMMENT \"COACH\" TO START",540,690,0.5,None)]),
]
SCRIM=["Dialogue: 1,0:00:00.00,0:00:03.20,Sub,,0,0,0,,{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0B0B0B&\\1a&H38&\\p1}m 0 0 l 1080 0 l 1080 572 l 0 572{\\p0}"]
render(SEG,"/home/user/output/clients/sample3_inside_a_live_session.mp4","/home/user/clients/samples/t3/",extra=SCRIM)
