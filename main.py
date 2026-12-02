import json,os,sys
from urllib.request import*
E=os.environ.get("MAKEFUN_ENV_URL") or sys.exit("no env")
def P(p,b):
 q=Request(E+p,data=json.dumps(b).encode(),headers={"content-type":"application/json"})
 try:
  with urlopen(q) as r:return json.load(r)
 except Exception as e:sys.exit(f"{p} {e}")
S=[-1]*128;J=[-1]*128;NM=[""]*32;MI=[0]*32
for s in range(32):
 r=s>>2;f=(s&3)*2+(r&1);NM[s]="abcdefgh"[f]+str(r+1);MI[s]=(7-r)*4+(f>>1)
 for d in range(4):
  a=r+(1 if d<2 else -1);c=f+(-1 if d%2==0 else 1)
  if 0<=a<8 and 0<=c<8:S[s*4+d]=a*4+(c>>1)
  a+=1 if d<2 else -1;c+=-1 if d%2==0 else 1
  if 0<=a<8 and 0<=c<8:J[s*4+d]=a*4+(c>>1)
PM=(2,5,5,3,1,3,3,0,2,5,5,3,5,7,7,4,6,9,9,7,10,12,12,9,13,16,16,14,0,0,0,0)
PK=(0,1,1,0,0,1,1,0,1,4,4,1,1,4,4,1,1,4,4,1,1,4,4,1,0,1,1,0,0,1,1,0)
V=[0]*160
for s in range(32):
 V[96+s]=100+PM[s];V[128+s]=300+PK[s];V[32+s]=-100-PM[MI[s]];V[s]=-300-PK[MI[s]]
SC=[0];N=[0];LIM=[40000];BM={};H=[0]
class X(Exception):pass
def j(b,s,sd,p,c,o):
 q=b[s];e=0
 for d in (range(4) if abs(q)==2 else (0,1) if sd>0 else (2,3)):
  t=S[s*4+d]
  if t>=0 and b[t]*sd<0:
   l=J[s*4+d]
   if l>=0 and not b[l]:
    e=1;w=b[t];b[t]=0;b[s]=0;b[l]=q
    if abs(q)==1 and (l>=28 if sd>0 else l<4):
     b[l]=2*sd;o.append((tuple(p+[l]),tuple(c+[t])));b[l]=q
    else:j(b,l,sd,p+[l],c+[t],o)
    b[t]=w;b[s]=q;b[l]=0
 if not e and len(p)>1:o.append((tuple(p),tuple(c)))
def g(b,sd):
 C=[];Q=[]
 for s in range(32):
  q=b[s]
  if q*sd>0:
   n=len(C);j(b,s,sd,[s],[],C)
   if len(C)==n:
    for d in (range(4) if abs(q)==2 else (0,1) if sd>0 else (2,3)):
     t=S[s*4+d]
     if t>=0 and not b[t]:Q.append(((s,t),()))
 return C or Q
def a(b,m,sd):
 p,c=m;q=b[p[0]];w=[]
 SC[0]-=V[(q+2)*32+p[0]]
 for x in c:w.append(b[x]);SC[0]-=V[(b[x]+2)*32+x];b[x]=0
 b[p[0]]=0;k=abs(q)==1 and (p[-1]>=28 if sd>0 else p[-1]<4);v=2*sd if k else q;b[p[-1]]=v;SC[0]+=V[(v+2)*32+p[-1]]
 return k,w
def u(b,m,sd,k,w):
 p,c=m;q=b[p[-1]];SC[0]-=V[(q+2)*32+p[-1]];b[p[-1]]=0;o=sd if k else q;b[p[0]]=o;SC[0]+=V[(o+2)*32+p[0]]
 for x,y in zip(c,w):b[x]=y;SC[0]+=V[(y+2)*32+x]
def Q(b,sd,al,be,nc):
 N[0]+=1
 if N[0]>LIM[0]:raise X
 if nc>=40:return 0
 m=g(b,sd)
 if not m:return-99999
 if not m[0][1]:return SC[0]*sd
 m.sort(key=lambda z:-len(z[1]))
 for z in m:
  k,w=a(b,z,sd);v=-Q(b,-sd,-be,-al,0);u(b,z,sd,k,w)
  if v>=be:return be
  if v>al:al=v
 return al
def s(b,sd,dep,al,be,nc,ply):
 N[0]+=1
 if N[0]>LIM[0]:raise X
 if nc>=40:return 0
 if dep<=0:return Q(b,sd,al,be,nc)
 m=g(b,sd)
 if not m:return-99999+ply
 m.sort(key=lambda z:(-len(z[1]),-((z[0][-1]>=28) if sd>0 else (z[0][-1]<4))))
 t=(tuple(b),sd);y=BM.get(t)
 if y in m:m.remove(y);m.insert(0,y)
 B=-10**9;Y=m[0]
 for z in m:
  k,w=a(b,z,sd);v=-s(b,-sd,dep-1,-be,-al,0 if z[1] else nc+1,ply+1);u(b,z,sd,k,w)
  if v>B:B=v;Y=z
  if B>al:al=B
  if al>=be:break
 BM[t]=Y
 return B
def c(b,sd,nc):
 m=g(b,sd)
 if len(m)==1:return m[0]
 if len(BM)>150000:BM.clear()
 N[0]=0;B=m[0];dep=9 if sum(1 for x in b if x)<=12 else 8;LIM[0]=40000 if H[0]<1200000 else 15000
 m.sort(key=lambda z:(-len(z[1]),-((z[0][-1]>=28) if sd>0 else (z[0][-1]<4))))
 try:
  R=[]
  for z in m:
   k,w=a(b,z,sd);v=-s(b,-sd,2,-10**9,10**9,0 if z[1] else nc+1,1);u(b,z,sd,k,w)
   R.append((v,z))
  R.sort(reverse=True);B=R[0][1];al=-10**9
  for v,z in R:
   k,w=a(b,z,sd);vv=-s(b,-sd,dep-1,-10**9,-al,0 if z[1] else nc+1,1);u(b,z,sd,k,w)
   if vv>al:al=vv;B=z
 except X:pass
 H[0]+=N[0]
 return B
def main():
 while True:
  G=P("/game",{})
  if G["status"]=="done":break
  H[0]=0
  while G["status"]=="your_move":
   f=G["position"].split();b=[0]*32;SC[0]=0
   mp={'.':0,'b':1,'B':2,'w':-1,'W':-2}
   for i,ch in enumerate(f[0]):
    v=mp[ch];b[i]=v;SC[0]+=V[(v+2)*32+i]
   sd=1 if f[1]=='b' else -1
   mv=c(b,sd,int(f[2]));ms="".join(NM[x] for x in mv[0])
   if ms not in G["legal_moves"]:ms=G["legal_moves"][0]
   G=P("/move",{"game":G["game"],"move":ms})
  print(f"game {G['game']}: {G['outcome']} by {G['reason']}",file=sys.stderr)
if __name__=="__main__":main()
