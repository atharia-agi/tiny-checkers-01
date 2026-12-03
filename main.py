import json,os,sys,urllib.request as Q
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit(0)
def post(p,b):
 r=Q.Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 return json.load(Q.urlopen(r))
N="abcdefgh"
def name(s):
 r=s>>2;return N[(s&3)*2+(r&1)]+str(r+1)
R=[1,1,-1,-1];F=[-1,1,-1,1];S=[-1]*128;J=[-1]*128
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[s*4+d]=a*4+(b>>1)
  a+=R[d];b+=F[d]
  if 0<=a<8 and 0<=b<8:J[s*4+d]=a*4+(b>>1)
P={".":0,"b":1,"B":2,"w":5,"W":6}
def parse(pos):return[P[c]for c in pos[:32]],0 if pos[33]=="b"else 1,int(pos[35:]or 0)
def far(s,t):return s==0 and t>=28 or s==1 and t<4
def rng(pc,s):return(0,3)if pc&3==2 else(0,1)if s==0 else(2,3)
def jp(sq,pc,pa,ca,o,bd,s):
 y=0;d0,d1=rng(pc,s)
 for d in range(d0,d1+1):
  l=J[sq*4+d]
  if l<0 or bd[l]:continue
  ms=S[sq*4+d];mid=bd[ms]
  if not mid or mid>>2==s:continue
  y=1;bd[ms]=0
  if pc&3==1 and far(s,l):o.append((pa+(l,),ca+((ms,mid),),1))
  else:jp(l,pc,pa+(l,),ca+((ms,mid),),o,bd,s)
  bd[ms]=mid
 if not y and ca:o.append((pa,ca,0))
def legal(bd,s):
 o=[];cap=0
 for sq in range(32):
  pc=bd[sq]
  if not pc or pc>>2!=s:continue
  d0,d1=rng(pc,s)
  for d in range(d0,d1+1):
   l=J[sq*4+d]
   if l<0 or bd[l]:continue
   m=bd[S[sq*4+d]]
   if m and m>>2!=s:cap=1;break
  if cap:break
 if cap:
  for sq in range(32):
   pc=bd[sq]
   if not pc or pc>>2!=s:continue
   bd[sq]=0;jp(sq,pc,(sq,),(),o,bd,s);bd[sq]=pc
  return o
 for sq in range(32):
  pc=bd[sq]
  if not pc or pc>>2!=s:continue
  d0,d1=rng(pc,s)
  for d in range(d0,d1+1):
   t=S[sq*4+d]
   if t<0 or bd[t]:continue
   o.append(((sq,t),(),1 if pc&3==1 and far(s,t)else 0))
 return o
def mk(bd,s,m):
 p,c,cr=m;pc=bd[p[0]]
 for q,v in c:bd[q]=0
 bd[p[0]]=0;bd[p[-1]]=(2|(s<<2))if cr else pc
def um(bd,s,m):
 p,c,cr=m;pc=bd[p[-1]]
 bd[p[-1]]=0;bd[p[0]]=(1|(s<<2))if cr else pc
 for q,v in c:bd[q]=v
def ev(bd,s,mv):
 z=0
 for sq in range(32):
  pc=bd[sq]
  if not pc:continue
  c=pc>>2;t=pc&3;r=sq>>2;v=130 if t==2 else 100
  if t==1:
   v+=(r if c==0 else 7-r)*4
   if r==0 and c==0 or r==7 and c==1:v+=8
  else:
   f=(sq&3)*2+(r&1);v+=int((7-abs(f-3.5)-abs(r-3.5))*2)
  z+=v if c==s else -v
 return z+len(mv)*2
M=1e9;TT={};BUD=[0]
class A(Exception):pass
def nm(bd,s,d,a,b,q):
 BUD[0]-=1
 if BUD[0]<0:raise A
 if q>=40:return 0
 k=(s,q,bytes(bd));e=TT.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=b:return e[1]
  if e[2]==2 and e[1]<=a:return e[1]
 mv=legal(bd,s)
 if not mv:return-M
 if d<=0 and not mv[0][1]:return ev(bd,s,mv)
 a0=a;mv.sort(key=lambda m:(len(m[1]),m[2]),reverse=1);best=-M
 for m in mv:
  mk(bd,s,m);v=-nm(bd,s^1,d-1,-b,-a,0 if m[1]else q+1);um(bd,s,m)
  if v>best:best=v
  if v>a:a=v
  if a>=b:break
 TT[k]=(d,best,2 if best<=a0 else 1 if best>=b else 0)
 return best
def text(m):return"".join(name(s)for s in m[0])
NODES=8000
def choose(pos,el):
 bd,s,q=parse(pos);mv=legal(bd,s)
 if not mv:return el[0]
 if len(mv)==1:return text(mv[0])
 global TT;TT={};best=text(mv[0])
 for d in range(1,13):
  BUD[0]=NODES;a=-M;bm=None;ok=1
  mv.sort(key=lambda m:(len(m[1]),m[2]),reverse=1)
  try:
   for m in mv:
    mk(bd,s,m);v=-nm(bd,s^1,d-1,-M,-a,0 if m[1]else q+1);um(bd,s,m)
    if v>a:a=v;bm=m
  except A:ok=0
  if ok and bm is not None:best=text(bm)
  if not ok:break
 if best not in el:best=el[0]
 return best
while 1:
 g=post("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  g=post("/move",{"game":g["game"],"move":choose(g["position"],g["legal_moves"])})
 print("game %d: %s by %s"%(g["game"],g["outcome"],g["reason"]),file=sys.stderr)
print("done: %s won, %s drawn, %s lost"%(g.get("wins"),g.get("draws"),g.get("losses")),file=sys.stderr)