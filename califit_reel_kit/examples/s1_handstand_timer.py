import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
M="/home/user/clients/mithun/"; SRC=M+"m_260110_vid.mp4"
ST=0.3; D=8.3                      # real-time (sp 1.0) so the timer is honest
T0, T1 = 1.0, 7.5                  # vertical at src 1.3s, leaves vertical at src 7.8s -> 6.5s hold
FEED=(440,24,848,1034); PIP=(1291,809,419,236)
SEG=[
 dict(kind="full",f=SRC,st=ST,d=D,sp=1.0,feed=FEED,pip=PIP,pipw=260,pipxy=(768,600),lab=(1040,766,"an9"),
      texts=[("Kick","HANDSTAND HOLD CHALLENGE",540,250,0,None),
             ("Sub","CAN YOU BEAT HIS TIME?",540,330,0,None)]),
 dict(kind="end",f=SRC,st=3.0,d=3.2,sp=1.0,feed=FEED,
      texts=[("Kick","YOUR TURN",540,300,0,None),("Hook","COMMENT\\N"+Y+"YOUR TIME",540,470,0,None),
             ("Sub","FREESTANDING · NO WALL",540,690,0.5,None)]),
]
ev=[]
TIM="{\\an6\\pos(%d,470)\\fnAnton\\fs230\\bord6\\shad4%s}%s"
SECS="{\\an4\\pos(%d,500)\\fnInter Display ExtraBold\\fs52\\bord4\\shad2%s}SEC"
X=650
# idle 0.0 before start
ev.append(f"Dialogue: 5,{ts(0)},{ts(T0)},Hook,,0,0,0,,"+TIM%(X,"\\c&HFFFFFF&\\fad(140,0)","0.0"))
ev.append(f"Dialogue: 5,{ts(0)},{ts(D)},Hook,,0,0,0,,"+SECS%(X+18,"\\c&HFFFFFF&\\fad(140,0)"))
n=int(round((T1-T0)*10))
for k in range(n):
    a=T0+k/10; b=T0+(k+1)/10
    ev.append(f"Dialogue: 5,{ts(a)},{ts(b)},Hook,,0,0,0,,"+TIM%(X,"\\c&H00D4FF&",f"{k/10:.1f}"))
ev.append(f"Dialogue: 5,{ts(T1)},{ts(D)},Hook,,0,0,0,,"+TIM%(X,"\\c&H00D4FF&\\t(0,180,\\fscx118\\fscy118)\\t(180,360,\\fscx100\\fscy100)",f"{(T1-T0):.1f}"))
# coach's real spoken cues (English words only), timed to the audio; source times minus ST
CUE="{\\an9\\pos(1040,818)\\fnInter Display ExtraBold\\fs44\\bord3\\shad1\\fad(80,80)}{\\c&H00D4FF&}COACH: {\\c&HFFFFFF&}%s"
for a,b,t in [(2.94,3.70,"“GOOD.”"),(4.20,5.45,"“FOCUS, FOCUS…”"),(5.60,6.30,"“GOOD.”")]:
    ev.append(f"Dialogue: 5,{ts(a-ST)},{ts(b-ST)},Hook,,0,0,0,,"+CUE%t)
tmp="/home/user/clients/samples/t1/"; silent=tmp+"silent.mp4"
render(SEG,silent,tmp,extra=ev)
mux_audio(silent,"/home/user/output/clients/sample1_handstand_hold_challenge.mp4",[(SRC,ST,D,0.0)],D+3.2)
