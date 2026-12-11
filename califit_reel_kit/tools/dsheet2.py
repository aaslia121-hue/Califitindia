# like dsheet but arbitrary pre-vf
import sys,subprocess,os
from PIL import Image,ImageDraw
out,f,pre,a,b,st=sys.argv[1],sys.argv[2],sys.argv[3],float(sys.argv[4]),float(sys.argv[5]),float(sys.argv[6]); H=int(sys.argv[7]) if len(sys.argv)>7 else 200
import tempfile; tmp=tempfile.mkdtemp(prefix="ds_"); os.makedirs(tmp,exist_ok=True)
for g in os.listdir(tmp): os.remove(os.path.join(tmp,g))
vf=(pre+"," if pre!="none" else "")+f"fps={1/st},scale=-2:{H}"
subprocess.run(["ffmpeg","-v","error","-ss",str(a),"-t",str(b-a),"-i",f,"-vf",vf,tmp+"/%04d.png"])
fs=sorted(os.listdir(tmp)); ims=[Image.open(os.path.join(tmp,x)) for x in fs]
w=ims[0].width; cols=max(1,min(len(ims),2000//w)); rows=(len(ims)+cols-1)//cols
sh=Image.new("RGB",(cols*w,rows*(H+16)),"white"); d=ImageDraw.Draw(sh)
for i,im in enumerate(ims):
    x=(i%cols)*w; y=(i//cols)*(H+16); sh.paste(im,(x,y)); d.text((x+3,y+H+2),f"{a+i*st:.1f}",fill=(255,0,0))
sh.save(out,quality=80)
