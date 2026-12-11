import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
SRC="/home/user/clients/yash/y_0304_clapping.mp4"
FEED=(472,290,450,410); PIP=(926,541,278,155)
L=dict(feed=FEED,pip=PIP,pipw=210,pipxy=(838,758),lab=(1060,898,"an9"))
HS,HD,HSP=13.45,1.30,0.4          # slow-mo replay of one rep (hook)
SS,SD=9.4,14.8                    # the full set, real time, with the coach's voice
hook=HD/HSP
SEG=[
 dict(kind="full",f=SRC,st=HS,d=HD,sp=HSP,pre="minterpolate=fps=60:mi_mode=blend",**L,
      texts=[("Kick","SLOW MOTION · LIVE ONLINE SESSION",540,250,0,None),("Lbl","CAN YOU\\N"+Y+"DO THIS?",540,440,0,None)]),
 dict(kind="full",f=SRC,st=SS,d=SD,sp=1.0,**L,
      texts=[("Kick","CLAPPING PUSH-UPS · AT HOME",540,250,0,None)]),
 dict(kind="end",f=SRC,st=22.6,d=3.2,sp=1.0,feed=FEED,
      texts=[("Kick","YOUR TURN",540,300,0,None),("Hook","HOW MANY\\N"+Y+"CAN YOU DO?",540,470,0,None),
             ("Sub","COMMENT YOUR NUMBER",540,690,0.5,None)]),
]
ev=[]
# rep counter, shown when the coach says each number (source times)
counts=[(11.54,1),(14.66,2),(16.76,3),(19.56,4),(21.42,5)]
for k,(t,n) in enumerate(counts):
    a=hook+(t-SS); b=hook+((counts[k+1][0]-SS) if k+1<len(counts) else SD)
    ev.append(f"Dialogue: 5,{ts(a)},{ts(b)},Hook,,0,0,0,,{{\\an5\\pos(540,470)\\fnAnton\\fs300\\bord6\\shad4\\c&H00D4FF&\\t(0,160,\\fscx120\\fscy120)\\t(160,320,\\fscx100\\fscy100)}}{n}")
    ev.append(f"Dialogue: 5,{ts(a)},{ts(b)},Hook,,0,0,0,,{{\\an5\\pos(540,640)\\fnInter Display ExtraBold\\fs40\\bord3\\shad1\\c&HFFFFFF&}}REPS")
ev.append(f"Dialogue: 5,{ts(hook)},{ts(hook+11.54-SS)},Hook,,0,0,0,,{{\\an5\\pos(540,470)\\fnAnton\\fs300\\bord6\\shad4\\c&HFFFFFF&\\fad(120,0)}}0")
ev.append(f"Dialogue: 5,{ts(hook)},{ts(hook+11.54-SS)},Hook,,0,0,0,,{{\\an5\\pos(540,640)\\fnInter Display ExtraBold\\fs40\\bord3\\shad1\\c&HFFFFFF&}}REPS")
# coach's spoken cues (English, as said), under the coach window
CUE="{\\an9\\pos(1060,952)\\fnInter Display ExtraBold\\fs44\\bord3\\shad1\\fad(80,80)}{\\c&H00D4FF&}COACH: {\\c&HFFFFFF&}%s"
for a,b,t in [(9.60,10.9,"“EXHALE AND UP”"),(13.30,14.3,"“GOOD”"),(23.40,24.2,"“NICE.”")]:
    ev.append(f"Dialogue: 5,{ts(hook+a-SS)},{ts(hook+b-SS)},Hook,,0,0,0,,"+CUE%t)
tmp="/home/user/clients/samples/t4/"
render(SEG,tmp+"silent.mp4",tmp,extra=ev)
mux_audio(tmp+"silent.mp4","/home/user/output/clients/sample4_clapping_pushups.mp4",[(SRC,SS,SD,hook)],hook+SD+3.2)
