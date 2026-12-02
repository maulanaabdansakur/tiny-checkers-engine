import json,os,sys,urllib.request as u
D=((1,-1),(1,1),(-1,-1),(-1,1))
S=[];J=[]
for i in range(32):
 r=i>>2;f=(i&3)*2+(r&1);s=[];j=[]
 for dr,df in D:
  a,b=r+dr,f+df
  if 0<=a<8 and 0<=b<8 and (a+b)%2==0:
   s.append(a*4+(b-(a&1))//2);c,e=r+2*dr,f+2*df
   j.append(c*4+(e-(c&1))//2 if 0<=c<8 and 0<=e<8 else -1)
  else:s.append(-1);j.append(-1)
 S.append(s);J.append(j)
P=[0,0,0,0,2,2,2,2,4,4,4,4,6,6,6,6,8,8,8,8,12,12,12,12,18,18,18,18,0,0,0,0]
K=[0,1,1,0,1,2,2,1,1,2,3,2,0,2,2,0,0,2,2,0,2,3,2,1,1,2,2,1,0,1,1,0]
def C(b,w,q,p,c,o):
 v=b[q];x=0
 for d in ((0,1) if v==1 else (2,3) if v==3 else (0,1,2,3)):
  m=S[q][d];l=J[q][d]
  if m<0 or l<0 or b[l]:continue
  t=b[m]
  if not t or (t<3)==(w==0):continue
  b[q]=0;b[m]=0;b[l]=v;p.append(l);c.append(m)
  r=l>>2
  if (v==1 and r==7) or (v==3 and r==0):o.append((tuple(p),tuple(c)));x=1
  elif C(b,w,l,p,c,o):x=1
  p.pop();c.pop();b[l]=0;b[m]=t;b[q]=v
 if not x and len(p)>1:o.append((tuple(p),tuple(c)))
 return x or len(p)>1
def G(b,w):
 o=[]
 for q in range(32):
  v=b[q]
  if v and (v<3)==(w==0):C(b,w,q,[q],[],o)
 if o:return o,1
 o=[]
 for q in range(32):
  v=b[q]
  if v and (v<3)==(w==0):
   for d in ((0,1) if v==1 else (2,3) if v==3 else (0,1,2,3)):
    t=S[q][d]
    if t>=0 and not b[t]:o.append(((q,t),()))
 return o,0
def A(b,m):
 p,c=m;n=b[:];v=n[p[0]];n[p[0]]=0
 for x in c:n[x]=0
 r=p[-1]>>2
 if v==1 and r==7:v=2
 elif v==3 and r==0:v=4
 n[p[-1]]=v;return n
def E(b):
 s=0;n=0
 for q in range(32):
  v=b[q]
  if not v:continue
  n+=1;r=q>>2;f=(q&3)*2+(r&1)
  if v==1:s+=100+P[q]+(6 if r==0 and f in(0,6) else 0)
  elif v==2:s+=130+K[q]*3
  elif v==3:s-=100+P[31-q]+(6 if r==7 and f in(1,7) else 0)
  else:s-=130+K[31-q]*3
 if s:s+= (1 if s>0 else -1)*(abs(s)*(24-n)//64)
 return s
N=0;L=10000;T={};R=[None]*64
def Q(b,w,m,a,B,y):
 global N;N+=1
 if N>L:raise TimeoutError
 z=-10**9
 for x in m:
  n=A(b,x);t,_=G(n,1-w)
  if not t:v=100000-y-1
  elif _:
   v=-Q(n,1-w,t,-B,-a,y+1)
  else:
   e=E(n);v=-(e if w else -e)
  if v>z:z=v
  if v>a:
   a=v
   if a>=B:break
 return z
def F(b,w,d,a,B,y,c):
 global N;N+=1
 if N>L:raise TimeoutError
 if c>=40:return 0
 m,h=G(b,w)
 if not m:return -100000+y
 if d<=0:
  if h:return Q(b,w,m,a,B,y)
  e=E(b);return e if w==0 else -e
 k=(tuple(b),w,c);t=T.get(k);g=None
 if t and t[0]>=d:
  _,v,f,g=t
  if f==0:return v
  if f==1 and v>=B:return v
  if f==2 and v<=a:return v
 r=R[y] if y<64 else None
 def o(x):
  z=0
  if x==g:z+=100000
  elif x==r:z+=50000
  z+=len(x[1])*1000;v=b[x[0][0]]
  if (v==1 and x[0][-1]>>2==7) or (v==3 and x[0][-1]>>2==0):z+=500
  return -z
 m.sort(key=o);z=-10**9;e=None;v=a
 for x in m:
  n=A(b,x)
  s=-F(n,1-w,d-1,-B,-v,y+1,0 if x[1] else c+1)
  if s>z:z=s;e=x
  if s>v:
   v=s
   if v>=B:
    if not x[1] and y<64:R[y]=x
    break
 T[k]=(d,z,2 if z<=a else 1 if z>=B else 0,e);return z
def M(b,w,c):
 m,_=G(b,w)
 if not m:return None
 if len(m)==1:return m[0]
 global N;N=0
 if len(T)>300000:T.clear()
 z=m[0]
 try:
  for d in range(1,30):
   a=-10**9;f=z;q=-10**9
   for x in sorted(m,key=lambda x:0 if x==z else 1):
    n=A(b,x)
    v=-F(n,1-w,d-1,-10**9,-a,1,0 if x[1] else c+1)
    if v>q:q=v;f=x
    if v>a:a=v
   z=f
 except TimeoutError:pass
 return z
U=os.environ.get("MAKEFUN_ENV_URL","")
L=int(os.environ.get("CHECKERS_NODES","10000"))
def p(t,y):
 q=u.Request(U+t,data=json.dumps(y).encode(),headers={"content-type":"application/json"})
 try:
  with u.urlopen(q) as r:return json.load(r)
 except u.HTTPError as e:sys.exit(f"{t}: HTTP {e.code} {e.read().decode(errors='replace')}")
def n(i):return "abcdefgh"[(i&3)*2+((i>>2)&1)]+str((i>>2)+1)
def main():
 if not U:sys.exit("MAKEFUN_ENV_URL is not set")
 while True:
  g=p("/game",{})
  if g["status"]=="done":break
  while g["status"]=="your_move":
   z=g["position"].split();b=[0]*32
   for i,ch in enumerate(z[0]):b[i]={'.':0,'b':1,'B':2,'w':3,'W':4}[ch]
   w=0 if z[1]=='b' else 1
   x=M(b,w,int(z[2]))
   if x is None:return
   g=p("/move",{"game":g["game"],"move":"".join(n(s) for s in x[0])})
if __name__=="__main__":main()
