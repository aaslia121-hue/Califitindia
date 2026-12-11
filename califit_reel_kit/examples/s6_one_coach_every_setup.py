import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
C="/home/user/clients/"
MAC=(800,112,958,1438)
def T(where,what):
    col=Y if where=="HOME" else ""
    return [("Lbl",col+where,540,400,0,None),("Sub",what,540,535,0,None)]
SEG=[
 dict(kind="full",f=C+"yash/y_0304_clapping.mp4",st=12.9,d=2.0,sp=1.0,feed=(472,290,450,410),pip=(926,541,278,155),pipw=210,
      pipxy=(838,758),lab=(1060,898,"an9"),texts=T("HOME","CLAPPING PUSH-UPS · YASH")),
 dict(kind="full",f=C+"gunja3/s_260605b.mov",st=3.5,d=4.5,sp=1.5,feed=(1477,115,715,1339),pip=(2197,1256,338,190),pipw=210,
      pre="delogo=x=1992:y=1110:w=32:h=44",pipxy=(663,585),lab=(885,725,"an9"),texts=T("GYM","BULGARIAN SPLIT SQUAT · GUNJA")),
 dict(kind="full",f=C+"mithun/m_260110_vid.mp4",st=1.3,d=3.0,sp=1.0,feed=(440,24,848,1034),pip=(1291,809,419,236),pipw=260,
      pipxy=(768,600),lab=(1040,766,"an9"),texts=T("HOME","HANDSTAND · MITHUN")),
 dict(kind="full",f=C+"gunja5/v_260902a.mov",st=9.5,d=4.4,sp=1.5,feed=MAC,pip=(1979,1231,556,312),pipw=210,
      pipxy=(107,585),lab=(107,725,"an7"),texts=T("GYM","SQUATS · GUNJA")),
 dict(kind="full",f=C+"yash/y_0824_pullups.mov",st=18.3,d=3.6,sp=1.0,feed=MAC,pip=(1977,1230,558,312),pipw=210,
      pipxy=(751,585),lab=(973,725,"an9"),texts=T("HOME","PULL-UPS · YASH")),
 dict(kind="full",f=C+"apra/a_240202a.mp4",st=18.5,d=4.0,sp=1.3,feed=(0,60,1800,2210),pip=(12,2271,400,548),pipw=200,
      pipxy=(848,585),lab=(1060,881,"an9"),texts=T("HOME","HEADSTAND · APRA")),
 dict(kind="end",f=C+"gunja3/s_260605b.mov",st=6.0,d=3.2,sp=1.0,feed=(1477,115,715,1339),pre="delogo=x=1992:y=1110:w=32:h=44",
      texts=[("Kick","LIVE · 1-ON-1 · ONLINE",540,300,0,None),("Hook","WHERE DO\\N"+Y+"YOU TRAIN?",540,470,0,None),
             ("Sub","COMMENT HOME OR GYM",540,690,0.5,None)]),
]
TOT=sum(s["d"]/s["sp"] for s in SEG[:-1])
ev=[f"Dialogue: 1,{ts(0)},{ts(TOT)},Sub,,0,0,0,,{{\\an7\\pos(0,0)\\bord0\\shad0\\1c&H0B0B0B&\\1a&H50&\\p1}}m 0 0 l 1080 0 l 1080 572 l 0 572{{\\p0}}",f"Dialogue: 5,{ts(0)},{ts(TOT)},Hook,,0,0,0,,{{\\an5\\pos(540,250)\\fnInter Display ExtraBold\\fs48\\bord3\\shad1\\c&H00D4FF&\\fsp6\\fad(150,0)}}ONE COACH · EVERY SETUP"]
render(SEG,"/home/user/output/clients/sample6_one_coach_every_setup.mp4","/home/user/clients/samples/t6/",extra=ev)
