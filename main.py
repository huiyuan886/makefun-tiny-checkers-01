import json,os,http.client as h
u=os.environ.get("MAKEFUN_ENV_URL") or exit("no env")
w=u.split("://",1)[-1].split(":");c=h.HTTPConnection(w[0],int((w[1:] or ["80"])[0]))
F="abcdefgh";K=[i//4 for i in range(32)];C=[(i%4)*2+i//4%2 for i in range(32)]
N=[]
for s in range(32):
 t=[]
 for dr,df in((1,-1),(1,1),(-1,-1),(-1,1)):
  r1,q1=K[s]+dr,C[s]+df
  if 0<=r1<8 and 0<=q1<8:
   m=r1*4+q1//2;r2,q2=r1+dr,q1+df;l=r2*4+q2//2 if 0<=r2<8 and 0<=q2<8 else -1;t.append((m,l))
  else:t.append((-1,-1))
 N.append(t)
M=[100+K[i]*6+(4 if 2<=C[i]<=5 else 0)for i in range(32)];W=[M[31-i]for i in range(32)];Y=[130+(6 if 2<=C[i]<=5 else 0)+(4 if 2<=K[i]<=5 else 0)for i in range(32)]
DD=[(0,1,2,3),(2,3),(),(0,1),(0,1,2,3)]
def J(s,p,b,pa,ca,o,sd):
 a=0
 for d in DD[p+2]:
  m,l=N[s][d]
  if l>=0 and not b[l] and b[m]*sd<0:
   a=1;q=b[m];b[m]=0;b[s]=0;b[l]=p
   if p==1 and l>27 or p==-1 and l<4:o.append((pa+(l,),ca+(m,)))
   else:J(l,p,b,pa+(l,),ca+(m,),o,sd)
   b[l]=0;b[s]=p;b[m]=q
 if not a and len(pa)>1:o.append((pa,ca))
def G(b,sd):
 o=[]
 for i,p in enumerate(b):
  if p*sd>0:
   for d in DD[p+2]:
    m,l=N[i][d]
    if l>=0 and not b[l] and b[m]*sd<0:J(i,p,b,(i,),(),o,sd);break
 if o:return o
 for i,p in enumerate(b):
  if p*sd>0:
   for d in DD[p+2]:
    m,_=N[i][d]
    if m>=0 and not b[m]:o.append(((i,m),()))
 return o
def A(b,m):
 pa,ca=m;pc=b[pa[0]];b[pa[0]]=0;cv=[]
 for q in ca:cv.append(b[q]);b[q]=0
 cr=(pc==1 and pa[-1]>27)or(pc==-1 and pa[-1]<4)
 b[pa[-1]]=2 if cr and pc>0 else-2 if cr else pc
 return(pa[0],pa[-1],tuple(zip(ca,cv)),pc)
def U(b,x):
 s,e,cc,pc=x;b[e]=0;b[s]=pc
 for q,v in cc:b[q]=v
def E(b):
 s=0;n=0
 for i,p in enumerate(b):
  if p==1:s+=M[i];n+=1
  elif p==2:s+=Y[i];n+=1
  elif p==-1:s-=W[i];n+=1
  elif p==-2:s-=Y[i];n+=1
 if n<=10:s+=s//4
 return s
T={};ND=[0];BUD=16000;KL={}
class X(Exception):pass
def O(ms,sd,bm,tm,pl):
 def k(m):
  v=0
  if m is tm:v+=10000
  if m==KL.get(pl):v+=5000
  for q in m[1]:v+=100 if abs(bm[q])==1 else 130
  if bm[m[0][0]]==1 and m[0][-1]>27 or bm[m[0][0]]==-1 and m[0][-1]<4:v+=500
  return v
 return sorted(ms,key=k,reverse=True)
def S(b,sd,d,a,be,pl,nc):
 ND[0]+=1
 if ND[0]>BUD:raise X
 if nc>=40 or pl>=400:return 0
 k=(tuple(b),sd);e=T.get(k)
 if e and e[0]>=d:
  if e[1]==0:return e[2]
  if e[1]==1 and e[2]>=be:return e[2]
  if e[1]==-1 and e[2]<=a:return e[2]
 ms=G(b,sd)
 if not ms:return -99999+pl
 if d<=0:
  v=E(b)*sd;cs=[m for m in ms if m[1]]
  if not cs or d<-12:return v
  if v>=be:return v
  a=max(a,v);ms=cs
 ao=a;bs=-10**9;bm=None;tm=e[3] if e else None
 for m in O(ms,sd,b,tm,pl):
  x=A(b,m);v=-S(b,-sd,d-1,-be,-a,pl+1,0 if m[1] else nc+1);U(b,x)
  if v>bs:bs=v;bm=m
  if bs>=be:
   if not m[1]:KL[pl]=m
   break
  a=max(a,bs)
 if d>0:T[k]=(d,1 if bs>=be else-1 if bs<=ao else 0,bs,bm)
 return bs
def R(b,sd,pl,nc):
 ms=G(b,sd)
 if not ms:return None
 if len(ms)==1:return ms[0]
 bm=ms[0];d=1;ND[0]=0
 while d<40:
  try:
   v=-10**9
   for m in O(ms,sd,b,bm,pl):
    x=A(b,m);z=-S(b,-sd,d-1,-10**9,10**9,pl+1,0 if m[1] else nc+1);U(b,x)
    if z>v:v=z;bm=m
  except X:break
  d+=1
 return bm
def p(a,b):
 for _ in range(3):
  try:
   c.request("POST",a,json.dumps(b),{"Content-Type":"application/json"});r=c.getresponse();d=r.read()
   if r.status<400:return json.loads(d)
  except Exception:pass
  try:c.close()
  except Exception:pass
 exit("env down")
def CH(g):
 s=g["position"].split();bd=[0]*32
 for i,ch in enumerate(s[0]):bd[i]={'b':1,'B':2,'w':-1,'W':-2}.get(ch,0)
 sd=1 if s[1]=='b' else-1
 mv=R(bd,sd,g["plies"],int(s[2]))
 if mv is None:return None
 t="".join(F[C[i]]+str(K[i]+1)for i in mv[0])
 return t if t in g["legal_moves"] else g["legal_moves"][0]
while 1:
 g=p("/game",{})
 if g.get("status")=="done":break
 while g.get("status")=="your_move":
  m=CH(g)
  if m is None:p("/resign",{"game":g["game"]});break
  g=p("/move",{"game":g["game"],"move":m})
