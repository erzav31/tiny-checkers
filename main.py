import json,os,sys,urllib.request
U=os.environ.get("MAKEFUN_ENV_URL")or""
R=[1,1,-1,-1];F=[-1,1,-1,1]
S=[[-1]*4 for _ in range(32)];J=[[-1]*4 for _ in range(32)]
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1)
 for d in range(4):
  a=r+R[d];b=f+F[d]
  if 0<=a<8 and 0<=b<8:S[q][d]=a*4+(b>>1)
  c=a+R[d];e=b+F[d]
  if 0<=c<8 and 0<=e<8:J[q][d]=c*4+(e>>1)
CR=[15<<28,15]
NM=["abcdefgh"[(q&3)*2+((q>>2)&1)]+str((q>>2)+1) for q in range(32)]
AD=[0,0,2,4,7,11,16,0];PM=[0]*32;PK=[0]*32
for q in range(32):
 r=q>>2;f=(q&3)*2+(r&1);m=AD[r]
 if 2<=r<=5 and 2<=f<=5:m+=3
 if f==0 or f==7:m-=1
 if r==0:m+=8 if f in(2,6) else 4 if f==4 else 0
 PM[q]=m;c=min(f,7-f)+min(r,7-r);PK[q]=3*c-6
BUD=20000;KV=150;N=[0];TT={};KI=[[-1,-1] for _ in range(128)];HI=[0]*1024
class A(Exception):pass
def L(m):return (m&-m).bit_length()-1
def jp(s,q,k,f,l,o,t,p,cr,pa,ou):
 a=0
 for d in range(f,l+1):
  n=J[q][d]
  if n<0 or o>>n&1:continue
  h=S[q][d]
  if not t>>h&1:continue
  a=1;v=p|1<<h
  if not k and cr>>n&1:ou.append((s,n,v,1,pa+(n,) if pa is not None else None))
  else:jp(s,n,k,f,l,o&~(1<<h),t&~(1<<h),v,cr,pa+(n,) if pa is not None else None,ou)
 if not a and p:ou.append((s,q,p,0,pa))
def gn(b,w,k,s,z=0):
 u=b if s==0 else w;t=w if s==0 else b;o=u|t;cr=CR[s];f=0 if s==0 else 2;c=[]
 m=u
 while m:
  q=L(m);m&=m-1;g=k>>q&1;h=0 if g else f;i=3 if g else f+1
  jp(q,q,g,h,i,o&~(1<<q),t,0,cr,(q,) if z else None,c)
 if c:
  z=set();y=[]
  for v in c:
   e=(v[0],v[1],v[2])
   if e not in z:z.add(e);y.append(v)
  return y
 y=[];m=u
 while m:
  q=L(m);m&=m-1;g=k>>q&1;h=0 if g else f;i=3 if g else f+1
  for d in range(h,i+1):
   n=S[q][d]
   if n>=0 and not o>>n&1:y.append((q,n,0,1 if not g and cr>>n&1 else 0,(q,n) if z else None))
 return y
def ev(b,w,k,s):
 a=0;p=0;n=0;m=b
 while m:
  q=L(m);m&=m-1;n+=1
  if k>>q&1:a+=KV;p+=PK[q]
  else:a+=100;p+=PM[q]
 m=w
 while m:
  q=L(m);m&=m-1;n+=1
  if k>>q&1:a-=KV;p-=PK[31-q]
  else:a-=100;p-=PM[31-q]
 a+=p+int(a*(24-n)/96)
 return a if s==0 else -a
def ap(b,w,k,s,v):
 f,t,c,r,_=v
 if s==0:u=b^1<<f^1<<t;e=w&~c
 else:u=w^1<<f^1<<t;e=b&~c
 n=k&~c
 if k>>f&1 or r:n|=1<<t
 n&=~(1<<f)
 return (u,e,n) if s==0 else (e,u,n)
def od(v,t,p):
 if len(v)<2:return v
 a,b=KI[p]
 def y(m):
  z=1000000 if t and m[0]==t[0] and m[1]==t[1] and m[2]==t[2] else 0
  if m[2]:z+=10000+m[2].bit_count()*100
  if m[3]:z+=5000
  h=m[0]*32+m[1]
  if h==a or h==b:z+=4000
  return -z-HI[h]
 return sorted(v,key=y)
def sr(b,w,k,s,d,a,e,p):
 N[0]+=1
 if N[0]>BUD:raise A
 z=(b,w,k,s);g=TT.get(z);t=None
 if g and g[0]>=d:
  if g[2]==0 or g[2]==1 and g[1]>=e or g[2]==2 and g[1]<=a:return g[1]
  t=g[3]
 v=gn(b,w,k,s)
 if not v:return -99990+p
 c=v[0][2]!=0
 if d<=0 and not c:return ev(b,w,k,s)
 if d<0:d=0
 v=od(v,t,p);o=-1000000;j=None;a0=a
 for m in v:
  x,y,n=ap(b,w,k,s,m)
  q=-sr(x,y,n,1-s,d-1,-e,-a,p+1)
  if q>o:o=q;j=m
  if q>a:
   a=q
   if a>=e:
    if not m[2]:
     KI[p][1]=KI[p][0];KI[p][0]=m[0]*32+m[1];HI[m[0]*32+m[1]]+=d*d
    break
 f=0 if o>a0 and o<e else 1 if o>=e else 2
 if len(TT)<300000:TT[z]=(d,o,f,j)
 return o
def bm(b,w,k,s):
 v=gn(b,w,k,s,1)
 if len(v)==1:return v[0]
 N[0]=0;j=v[0];d=1
 while d<=12:
  try:
   a=-1000000;c=None;h=-1000000
   for m in od(v,None,0):
    x,y,n=ap(b,w,k,s,m)
    q=-sr(x,y,n,1-s,d-1,-1000000,-a,1)
    if q>h:h=q;c=m
    if q>a:a=q
   j=c;d+=1
  except A:break
 return j
def ps(t):
 x=t.split();b=w=k=0
 for i,ch in enumerate(x[0]):
  if ch=='b':b|=1<<i
  elif ch=='B':b|=1<<i;k|=1<<i
  elif ch=='w':w|=1<<i
  elif ch=='W':w|=1<<i;k|=1<<i
 return b,w,k,0 if x[1]=='b' else 1
def po(p,y):
 q=urllib.request.Request(U+p,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 with urllib.request.urlopen(q) as r:return json.load(r)
if __name__=="__main__":
 if not U:sys.exit("no env")
 while True:
  g=po("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   b,w,k,s=ps(g["position"])
   g=po("/move",{"game":g["game"],"move":"".join(NM[q] for q in bm(b,w,k,s)[4])})
