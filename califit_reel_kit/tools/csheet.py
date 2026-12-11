import sys,subprocess,glob,os,json
from PIL import Image,ImageDraw
out=sys.argv[1]; files=sys.argv[2:]; rows=[]
for f in files:
    d=float(subprocess.run(["ffprobe","-v","error","-show_entries","format=duration","-of","csv=p=0",f],capture_output=True,text=True).stdout or 0)
    fr=[]
    for k in range(8):
        t=d*(k+0.5)/8
        import tempfile; p=os.path.join(tempfile.gettempdir(),"cs.png")
        subprocess.run(["ffmpeg","-v","error","-y","-ss",f"{t:.2f}","-i",f,"-frames:v","1","-vf","scale=-2:170",p])
        try: fr.append(Image.open(p).copy())
        except: pass
    if not fr: continue
    w=sum(i.width for i in fr); r=Image.new("RGB",(w,186),"white"); x=0
    ImageDraw.Draw(r).text((2,172),f"{os.path.basename(f)}  {d:.0f}s  {fr[0].width}x170",fill=(255,0,0))
    for i in fr: r.paste(i,(x,0)); x+=i.width
    rows.append(r)
W=max(r.width for r in rows); sh=Image.new("RGB",(W,186*len(rows)),"white")
for i,r in enumerate(rows): sh.paste(r,(0,186*i))
sh.save(out,quality=80)
