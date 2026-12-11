import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
SRC="/home/user/clients/mithun/m_251222_a.mp4"
FEED=(812,120,1336,1645); PIP=(2156,1350,696,396)
L=dict(feed=FEED,pip=PIP,pipw=260,pipxy=(20,585),lab=(20,751,"an7"))
V0,V1=2.1,34.8                       # vertical -> leaves vertical (source s)
PARTS=[(2.5,11.5,1.0),(14.0,17.0,4.0),(31.0,5.0,1.0)]   # (src start, src dur, speed)
SEG=[dict(kind="full",f=SRC,st=s,d=d,sp=sp,**L,texts=[]) for s,d,sp in PARTS]
SEG[1]["texts"]=[("Sub","4× SPEED",880,1500,0,None)]
SEG.append(dict(kind="end",f=SRC,st=20.0,d=3.4,sp=1.0,feed=FEED,
      texts=[("Kick","32 SECONDS · UPSIDE DOWN",540,300,0,None),("Hook","HIPS.\\N"+Y+"BREATHE.",540,470,0,None),
             ("Sub","COMMENT \"COACH\" FOR 1-ON-1",540,690,0.5,None)]))
def out_t(src):                       # source time -> output time
    T=0
    for s,d,sp in PARTS:
        if s<=src<=s+d: return T+(src-s)/sp
        T+=d/sp
    return None
TOT=sum(d/sp for s,d,sp in PARTS)
ev=[]
TOPK="{\\an5\\pos(540,215)\\fnInter Display ExtraBold\\fs46\\bord3\\shad1\\c&H00D4FF&\\fsp6}MITHUN · LIVE ONLINE SESSION"
TOPS="{\\an5\\pos(540,290)\\fnInter Display SemiBold\\fs54\\bord4\\shad2\\c&HFFFFFF&}WHAT I SAY DURING A HANDSTAND"
for t in (TOPK,TOPS): ev.append(f"Dialogue: 5,{ts(0)},{ts(TOT)},Hook,,0,0,0,,"+t)
TIM="{\\an6\\pos(660,450)\\fnAnton\\fs210\\bord6\\shad4\\c&H00D4FF&%s}%s"
SECS="{\\an4\\pos(678,478)\\fnInter Display ExtraBold\\fs46\\bord4\\shad2\\c&HFFFFFF&}SEC"
ev.append(f"Dialogue: 5,{ts(0)},{ts(TOT)},Hook,,0,0,0,,"+SECS)
# timer: one event per 0.1 s of real hold time, placed at its output time
k=int(round((2.5-V0)*10)); prev=None
pts=[]
x=2.5
while x<V1-1e-6:
    o=out_t(x)
    if o is not None: pts.append((o,x))
    x=round(x+0.1,2)
for i,(o,x) in enumerate(pts):
    o2=pts[i+1][0] if i+1<len(pts) else out_t(V1)
    if o2-o<0.02: continue
    ev.append(f"Dialogue: 5,{ts(o)},{ts(o2)},Hook,,0,0,0,,"+TIM%("",f"{x-V0:.1f}"))
ev.append(f"Dialogue: 5,{ts(out_t(V1))},{ts(TOT)},Hook,,0,0,0,,"+TIM%("\\t(0,180,\\fscx118\\fscy118)\\t(180,360,\\fscx100\\fscy100)",f"{V1-V0:.1f}"))
# coach's spoken cues (English words, clearly audible), source times
CUE="{\\an7\\pos(20,800)\\fnInter Display ExtraBold\\fs46\\bord3\\shad1\\fad(80,80)}{\\c&H00D4FF&}COACH: {\\c&HFFFFFF&}%s"
for a,b,t in [(3.50,4.60,"“HIPS.”"),(5.45,6.60,"“THAT'S IT.”"),(11.85,13.60,"“BREATHING, BREATHING.”")]:
    ev.append(f"Dialogue: 5,{ts(out_t(a))},{ts(out_t(b))},Hook,,0,0,0,,"+CUE%t)
tmp="/home/user/clients/samples/t5/"
render(SEG,tmp+"silent.mp4",tmp,extra=ev)
mux_audio(tmp+"silent.mp4","/home/user/output/clients/sample5_coach_voice_handstand.mp4",
          [(SRC,2.5,11.5,0.0),(SRC,31.0,5.0,out_t(31.0))],TOT+3.4)
print("hold",V1-V0)
