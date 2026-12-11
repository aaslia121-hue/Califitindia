import sys,subprocess,os
from PIL import Image,ImageDraw
out=sys.argv[1]; files=sys.argv[2:]; N=8; H=150
rows=[]
for f in files:
    d=float(subprocess.check_output(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f]))
    ims=[]
    for k in range(N):
        t=d*(k+0.5)/N; p=out+".f.jpg"
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf",f"scale=-2:{H}",p])
        im=Image.open(p).copy(); d2=ImageDraw.Draw(im); d2.text((3,3),f"{t:.0f}s",fill=(255,0,0)); ims.append(im)
    w=sum(i.width for i in ims)+200; r=Image.new("RGB",(w,H),"white"); x=200
    ImageDraw.Draw(r).text((4,60),os.path.basename(f)+f"\n{d:.0f}s",fill=(0,0,0))
    for i in ims: r.paste(i,(x,0)); x+=i.width
    rows.append(r)
W=max(r.width for r in rows); sh=Image.new("RGB",(W,H*len(rows)),"white")
for k,r in enumerate(rows): sh.paste(r,(0,k*H))
sh.save(out,quality=80)
