import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
M="/home/user/clients/mithun/"; G="/home/user/clients/gunja4/"; A="/home/user/clients/apra/"; YS="/home/user/clients/yash/"
MAC=dict(feed=(800,112,958,1438),pip=(1977,1230,558,312))
SEG=[
 dict(kind="full",f=M+"m_260110_vid.mp4",st=0.0,d=8.8,sp=1.4,feed=(432,0,864,1058),pip=(1291,809,419,236),
      texts=[("Kick","1-ON-1 · LIVE · FROM ANYWHERE",540,285,0,None),("Hook","ONLINE COACHING\\N"+Y+"LOOKS LIKE THIS",540,430,0,None)]),
 dict(kind="split",d=6.44,mode="lr",y0=560,
      A=dict(f=G+"t_260605c.mov",st=7.2,sp=1.6,crop=(90,240,740,1320)),
      B=dict(f=G+"t_260605c.mov",st=7.2,sp=1.6,crop=(1477,115,715,1339),pre="delogo=x=1984:y=1164:w=34:h=46"),
      texts=[("Kick","STEP 1",540,330,0,None),("Lbl","YOUR OWN "+Y+"PLAN",540,410,0,None)]),
 dict(kind="full",f=YS+"y_0824_pullups.mov",st=18.3,d=3.6,sp=1.0,**MAC,
      texts=[("Kick","STEP 2",540,330,0,None),("Lbl","EVERY REP "+Y+"WATCHED",540,410,0,None)]),
 dict(kind="full",f=A+"a_240202a.mp4",st=15.5,d=18.0,sp=2.5,feed=(0,60,1800,2210),pip=(12,2271,400,548),pipw=200,
      texts=[("Kick","STEP 3",540,330,0,None),("Lbl","SKILLS "+Y+"UNLOCKED",540,410,0,None)]),
 dict(kind="full",f="/home/user/clients/gunja5/v_260902a.mov",st=9.5,d=9.6,sp=1.5,feed=(800,112,958,1438),pip=(1979,1231,556,312),pipw=210,
      pipxy=(107,585),lab=(107,725,"an7"),
      texts=[("Kick","GYM OR HOME",540,330,0,None),("Lbl","BOTH "+Y+"WORK",540,410,0,None)]),
 dict(kind="end",f=M+"m_260110_vid.mp4",st=3.0,d=3.0,sp=1.0,feed=(432,0,864,1058),
      texts=[("Kick","1-ON-1 ONLINE COACHING",540,295,0,None),("Hook","YOUR COACH\\N"+Y+"ON CALL",540,460,0,None),
             ("Sub","COMMENT \"COACH\" TO START",540,665,0.6,None)]),
]
render(SEG,"/home/user/output/clients/r5_what_online_coaching_looks_like.mp4","/home/user/clients/reels6/t5/")
