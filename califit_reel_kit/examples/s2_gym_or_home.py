import sys; sys.path.insert(0,"/home/user/tools")
from creel import *
YP="/home/user/clients/yash/y_0824_pullups.mov"; GS="/home/user/clients/gunja5/v_260902a.mov"
MF=(800,112,958,1438)
def sp(d,ya,gb,texts): return dict(kind="split",d=d,mode="lr",y0=540,
    A=dict(f=YP,st=ya,sp=1.0,crop=MF,pre="eq=gamma=1.35:brightness=0.03"),B=dict(f=GS,st=gb,sp=1.5,crop=MF),texts=texts)
CH=[("ChipW",("HOME",60),0,0,0,None)]
SEG=[
 sp(3.6,18.3,9.5,[("Kick","1-ON-1 ONLINE COACHING",540,300,0,None),("Lbl","GYM "+Y+"OR HOME?",540,410,0,None)]),
 sp(2.6,27.0,14.9,[("Kick","OUR ANSWER",540,300,0,None),("Lbl","BOTH "+Y+"WORK",540,410,0,None)]),
 dict(kind="end",f=GS,st=12.0,d=3.2,sp=1.0,feed=MF,
      texts=[("Kick","YOUR PLAN · YOUR SETUP",540,300,0,None),("Hook","TRAIN\\N"+Y+"ANYWHERE",540,470,0,None),
             ("Sub","COMMENT \"COACH\" TO START",540,690,0.5,None)]),
]
# panel tags (bottom of each panel, over floor area)
ev=[]
T=0
for s in SEG[:2]:
    for x,t in [(285,"HOME"),(795,"GYM")]:
        ev.append(f"Dialogue: 4,{ts(T)},{ts(T+s['d'])},Chip,,0,0,0,,{{\\an2\\pos({x},1430)\\fs64\\fad(120,80)}}{t}")
    T+=s["d"]
render(SEG,"/home/user/output/clients/sample2_gym_or_home.mp4","/home/user/clients/samples/t2/",extra=ev)
