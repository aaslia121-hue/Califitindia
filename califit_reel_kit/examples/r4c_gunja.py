import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
G="/home/user/clients/gunja3/"
PW=210; PH=118   # pip box = 222 x 130
# split squat: feed shown 710 wide at x 185..895 -> pip top-right corner
SQ=dict(f=G+"s_260605b.mov",feed=(1477,115,715,1339),pip=(2197,1256,338,190),pipw=PW,pre="delogo=x=1992:y=1110:w=32:h=44",
        pipxy=(895-10-222,585),lab=(895-10,725,"an9"))
# pulling: feed 886 wide at x 97..983 -> pip top-right (window/blinds there)
PL=dict(f=G+"s_260903.mov",feed=(800,112,958,1438),pip=(1979,1229,556,315),pipw=PW,
        pipxy=(983-10-222,585),lab=(983-10,725,"an9"))
# press: pip top-left (plain wall there; dumbbells stay centre)
PR=dict(f=G+"s_260925.mov",feed=(800,112,958,1438),pip=(1979,1229,556,315),pipw=160,
        pre="delogo=x=1006:y=980:w=34:h=46",pipxy=(97+10,585),lab=(97+10,578,"an1"))
SEG=[
 dict(kind="full",st=3.5,d=10.5,sp=1.5,**SQ,
      texts=[("Kick","CLIENT RESULT · GUNJA",540,262,0,3.2),("Hook","3+ YEARS\\N"+Y+"ONLINE",540,405,0,3.2),
             ("Kick","JUNE 2026",540,330,3.2,None),("Lbl","SPLIT "+Y+"SQUATS",540,410,3.2,None)]),
 dict(kind="full",st=0.0,d=12.5,sp=1.8,**PL,
      texts=[("Kick","SEPTEMBER 2026",540,330,0,None),("Lbl","PULLING "+Y+"STRENGTH",540,410,0,None)]),
 dict(kind="full",st=4.0,d=9.0,sp=1.5,**PR,
      texts=[("Kick","SEPTEMBER 2026",540,330,0,None),("Lbl","PRESSING "+Y+"STRENGTH",540,410,0,None)]),
 dict(kind="end",st=13.2,d=3.0,sp=1.0,f=PR["f"],feed=PR["feed"],pre=PR["pre"],
      texts=[("Kick","CONSISTENCY > INTENSITY",540,295,0,None),("Hook","ONLINE COACHING\\N"+Y+"REAL RESULTS",540,460,0,None),
             ("Sub","COMMENT \"COACH\" TO START",540,665,0.6,None)]),
]
render(SEG,"/home/user/output/clients/r4_gunja_3_years_online.mp4","/home/user/clients/reels6/t4c/")
