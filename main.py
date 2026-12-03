import json,os,sys,urllib.request as u,urllib.error
E=os.environ.get("MAKEFUN_ENV_URL")or sys.exit()
F="abcdefgh"
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)];M=[[-1]*32 for _ in range(32)]
for s in range(32):
 r=s//4;f=s%4*2+r%2
 for d,(a,b) in enumerate(((1,-1),(1,1),(-1,-1),(-1,1))):
  x,y=r+a,f+b
  if 0<=x<8 and 0<=y<8:S[s][d]=x*4+(y-x%2)//2
  x,y=r+2*a,f+2*b
  if 0<=x<8 and 0<=y<8:J[s][d]=x*4+(y-x%2)//2;M[s][J[s][d]]=S[s][d]
def D(p):return range(4)if abs(p)==2 else range(2)if p>0 else range(2,4)
def C(b,s,p,t,k,o):
 h=0
 for d in D(p):
  m,l=S[s][d],J[s][d]
  if m>=0 and l>=0 and not b[l] and b[m] and(b[m]>0)!=(p>0)and m not in k:
   h=1;q=b[m];b[m]=0;b[s]=0;b[l]=p
   if abs(p)==1 and(l>=28 if p>0 else l<4):o.append(t+[l])
   else:C(b,l,p,t+[l],k+[m],o)
   b[m]=q;b[s]=p;b[l]=0
 if not h and len(t)>1:o.append(t)
def P(b,v):
 o=[]
 for s in range(32):
  p=b[s]
  if p and(p>0)==(v>0):C(b,s,p,[s],[],o)
 return o
def G(b,v):
 o=P(b,v)
 if o:return o
 for s in range(32):
  p=b[s]
  if p and(p>0)==(v>0):
   for d in D(p):
    l=S[s][d]
    if l>=0 and not b[l]:o.append([s,l])
 return o
def A(b,t):
 p=b[t[0]];b[t[0]]=0;k=[]
 for a,c in zip(t,t[1:]):
  if abs(c-a)>6:m=M[a][c];k+=[(m,b[m])];b[m]=0
 w=abs(p)==1 and(t[-1]>=28 if p>0 else t[-1]<4)
 b[t[-1]]=2 if p>0 and w else-2 if w else p
 return k,w
def U(b,t,k,w):
 p=b[t[-1]];b[t[-1]]=0
 for m,q in k:b[m]=q
 b[t[0]]=1 if p==2 and w else-1 if p==-2 and w else p
def V(b,v):
 s=0
 for i,p in enumerate(b):
  if p:
   r,f=i//4,i%4*2+(i//4)%2
   if abs(p)==1:w=100+(r if p>0 else 7-r)*6+(5 if f in(3,4)else 0)+(8 if(p>0 and r==0)or(p<0 and r==7)else 0)
   else:w=300+(7-abs(2*f-7)-abs(2*r-7))*2
   s+=w if p>0 else-w
 return s*v+4
N=[0];T={}
class X(Exception):pass
def K():
 N[0]+=1
 if N[0]&1023==0 and N[0]>20000:raise X
def O(b,v):
 return sorted(P(b,v),key=lambda m:-sum((300 if abs(b[M[a][c]])==2 else 100)for a,c in zip(m,m[1:])if abs(c-a)>6)-999*len(m))
def Q(b,v,a,e,n):
 K();s=V(b,v)
 if s>=e:return e
 if s>a:a=s
 if n>=40:return 0
 for t in O(b,v):
  k,w=A(b,t);z=-Q(b,-v,-e,-a,0);U(b,t,k,w)
  if z>a:
   a=z
   if a>=e:break
 return a
def R(b,v,d,a,e,y,n):
 K()
 if n>=40:return 0
 z=(tuple(b),v);c=T.get(z)
 if c and c[0]>=d:
  _,g,w,m=c
  if g==0:return w
  if g==1 and w>a:a=w
  if g==2 and w<e:e=w
  if a>=e:return w
 if d==0:return Q(b,v,a,e,n)
 o=G(b,v)
 if not o:return-100000+y
 o.sort(key=lambda t:(0 if c and t==c[3]else 1,-len(t),-(1 if abs(b[t[0]])==1 and(t[-1]>=28 if b[t[0]]>0 else t[-1]<4)else 0)))
 B=-10**9;H=o[0];a0=a
 for t in o:
  k,w=A(b,t);z2=-R(b,-v,d-1,-e,-a,y+1,0 if k else n+1);U(b,t,k,w)
  if z2>B:B,H=z2,t
  if B>a:a=B
  if a>=e:break
 T[(tuple(b),v)]=(d,2 if B<=a0 else 1 if B>=e else 0,B,H)
 return B
def H(b,v,n):
 o=G(b,v)
 if len(o)==1:return o[0]
 N[0]=0;B=o[0];q=list(b)
 try:
  for d in range(1,13):
   a=-10**9;s=[]
   for t in o:
    k,w=A(b,t);z=-R(b,-v,d-1,-10**9,-a,1,0 if k else n+1);U(b,t,k,w);s.append((z,t))
    if z>a:a=z
   s.sort(key=lambda x:-x[0]);B=s[0][1];o=[t for _,t in s]
 except X:b[:]=q
 return B
def W(i):return F[i%4*2+(i//4)%2]+str(i//4+1)
def Y(p):
 r={".":0,"b":1,"B":2,"w":-1,"W":-2}
 return [r[c]for c in p.split()[0]]
def Z(p,y):
 q=u.Request(E+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q)as r:return json.load(r)
 except urllib.error.HTTPError as e:sys.exit(p+": HTTP "+str(e.code))
while 1:
 g=Z("/game",{})
 if g["status"]=="done":break
 while g["status"]=="your_move":
  p=g["position"].split();b=Y(g["position"]);v=1 if p[1]=="b" else-1
  m="".join(W(i)for i in H(b,v,int(p[2])))
  if m not in g["legal_moves"]:m=g["legal_moves"][0]
  g=Z("/move",{"game":g["game"],"move":m})
 print("game",g["game"],g["outcome"],g["reason"],file=sys.stderr)
print("done:",g.get("wins"),"won",g.get("draws"),"drawn",g.get("losses"),"lost",file=sys.stderr)
