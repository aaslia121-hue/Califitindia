import sys,requests,os
CA="/root/.ccr/ca-bundle.crt"; s=requests.Session(); s.verify=CA
fid,out=sys.argv[1],sys.argv[2]
u=f"https://drive.usercontent.google.com/download?id={fid}&export=download&confirm=t"
r=s.get(u,headers={"Range":"bytes=0-0"},timeout=60)
if r.status_code!=206: print("BLOCKED",out,r.status_code); sys.exit(1)
n=int(r.headers["Content-Range"].split("/")[1]); CH=8*1024*1024
with open(out+".tmp","wb") as f:
    p=0
    while p<n:
        q=min(n-1,p+CH-1); r=s.get(u,headers={"Range":f"bytes={p}-{q}"},timeout=120)
        if r.status_code!=206: print("BLOCKED mid",out,p); sys.exit(1)
        f.write(r.content); p=q+1
os.rename(out+".tmp",out); print("ok",out,n)
