import os,json
from urllib.request import Request as Rq,urlopen as UO
U=os.environ["MAKEFUN_ENV_URL"]
ST=[];JP=[];NM=[]
for i in range(32):
 r=i>>2;f=2*(i&3)+(r&1);NM.append("abcdefgh"[f]+str(r+1))
 st=[];jp=[]
 for dr in(-1,1):
  for df in(-1,1):
   R,F=r+dr,f+df
   if 0<=R<8 and 0<=F<8:
    j=R*4+(F>>1);st.append((j,dr))
    R2,F2=R+dr,F+df
    if 0<=R2<8 and 0<=F2<8:jp.append((j,R2*4+(F2>>1),dr))
 ST.append(st);JP.append(jp)
def cp(b,i,s,p,o):
 f=0;K=b[i].isupper();fw=1 if s=="b" else -1
 for m,d,dr in JP[i]:
  if b[m]!="." and b[m].lower()!=s and b[d]=="." and (K or dr==fw):
   f=1;n=list(b);n[m]=".";n[i]="."
   if not K and ((s=="b" and d>>2==7) or (s=="w" and d>>2==0)):
    n[d]="B" if s=="b" else "W";o.append(p+[d])
   else:
    n[d]=b[i];cp(n,d,s,p+[d],o)
 if not f and len(p)>1:o.append(p)
def gn(b,s):
 C=[]
 for i,c in enumerate(b):
  if c!="." and c.lower()==s:cp(b,i,s,[i],C)
 if C:return C
 M=[];fw=1 if s=="b" else -1
 for i,c in enumerate(b):
  if c=="." or c.lower()!=s:continue
  K=c.isupper()
  for j,dr in ST[i]:
   if (K or dr==fw) and b[j]==".":M.append([i,j])
 return M
def ap(b,p,s):
 n=list(b);i=p[0]
 for k in p[1:]:
  for m,d,dr in JP[i]:
   if d==k:n[m]=".";break
  n[k]=n[i];n[i]=".";i=k
 if n[i] in "bw" and ((n[i]=="b" and i>>2==7) or (n[i]=="w" and i>>2==0)):n[i]=n[i].upper()
 return n
def ev(b,s):
 v=0
 for i,c in enumerate(b):
  if c==".":continue
  if c=="b":v+=100+(i>>2)*6
  elif c=="B":v+=145
  elif c=="w":v-=100+(7-(i>>2))*6
  else:v-=145
 return v if s=="b" else -v
N=[0]
def sr(b,s,d,a,bt):
 N[0]-=1
 if N[0]<0:return ev(b,s)
 M=gn(b,s)
 if not M:return -9000-d
 if d<1:return ev(b,s)
 M.sort(key=len,reverse=True)
 for p in M:
  v=-sr(ap(b,p,s),"w" if s=="b" else "b",d-1,-bt,-a)
  if v>a:a=v
  if a>=bt:break
 return a
def bst(b,s):
 bm=None;lo=-99999
 for d in range(1,11):
  N[0]=18000;M=gn(b,s)
  if not M:return None
  M.sort(key=len,reverse=True)
  a=-99999;cur=None
  for p in M:
   v=-sr(ap(b,p,s),"w" if s=="b" else "b",d-1,-99999,-a)
   if v>a:a=v;cur=p
   if N[0]<0:break
  if cur and N[0]>=0:bm=cur
  if N[0]<0 or len(M)==1:break
  lo=a
 return "".join(NM[k] for k in bm)
def P(p,d):
 return json.load(UO(Rq(U+p,json.dumps(d).encode(),{"Content-Type":"application/json"})))
while 1:
 g=P("/game",{})
 if g.get("status")=="done":break
 if g.get("status")=="your_move":
  q=g["position"].split()
  mv=bst(q[0],q[1])
  g=P("/move",{"game":g["game"],"move":mv})
  if g.get("status")=="done":break
