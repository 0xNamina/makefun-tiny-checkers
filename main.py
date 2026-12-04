import json,os,sys,urllib.request
U=os.environ.get('MAKEFUN_ENV_URL') or sys.exit('no env')
F='abcdefgh'
S=[[]for _ in range(32)];J=[[]for _ in range(32)]
for i in range(32):
 r=i//4;f=(i%4)*2+r%2
 for d,e in((1,1),(-1,1),(1,-1),(-1,-1)):
  a,b=f+d,r+e
  if 0<=a<8 and 0<=b<8:
   S[i].append(b*4+((a-(b&1))//2))
   c,g=f+2*d,r+2*e
   if 0<=c<8 and 0<=g<8:J[i].append((g*4+((c-(g&1))//2),b*4+((a-(b&1))//2)))
def gen(b,s):
 r=[]
 def ex(b,i,p,q):
  f=0
  for k,j in J[i]:
   if b[k]=='.' and b[j]!='.' and b[j].lower()!=s:
    if p.islower() and (k//4-i//4)*(1 if s=='b' else -1)<0:continue
    f=1
    n=b[:];n[i]='.';n[j]='.';n[k]=p
    t=7 if s=='b' else 0
    if p.islower() and k//4==t:n[k]=p.upper();r.append((q+[k],n))
    else:ex(n,k,p,q+[k])
  if not f and len(q)>1:r.append((q,b))
 for i,p in enumerate(b):
  if p!='.' and p.lower()==s:ex(b,i,p,[i])
 if r:return r
 for i,p in enumerate(b):
  if p!='.' and p.lower()==s:
   for k in S[i]:
    if b[k]=='.':
     if p.islower() and (k//4-i//4)*(1 if s=='b' else -1)<0:continue
     n=b[:];n[i]='.';t=7 if s=='b' else 0
     n[k]=p.upper() if p.islower() and k//4==t else p
     r.append(([i,k],n))
 return r
def ev(b):
 s=0
 for i,p in enumerate(b):
  if p!='.':
   r=i//4;f=(i%4)*2+r%2
   v=100 if p.islower() else 165
   if p.islower():
    a=r if p=='b' else 7-r
    v+=a*7+(10 if a==0 else 0)
   if 2<=f<=5 and 2<=r<=5:v+=6
   s+=v if p in 'bB' else -v
 return s
T={}
N=[0]
LIM=12000
def hascap(b,s):
 for i,p in enumerate(b):
  if p!='.' and p.lower()==s:
   for k,j in J[i]:
    if b[k]=='.' and b[j]!='.' and b[j].lower()!=s and (p.isupper() or (k//4-i//4)*(1 if s=='b' else -1)>0):return 1
 return 0
def qs(b,s,al,be):
 if not hascap(b,s):return ev(b)*(1 if s=='b' else -1)
 ms=gen(b,s)
 o='w' if s=='b' else 'b'
 be2=-10**9
 for m,n in ms:
  v=-qs(n,o,-be,-al)
  if v>be2:be2=v
  if be2>al:al=be2
  if al>=be:break
 return be2
def neg(b,s,d,al,be,pl):
 N[0]+=1
 if N[0]>LIM:raise StopIteration
 k=''.join(b)+s
 e=T.get(k)
 if e and e[0]>=d:
  if e[2]==0:return e[1]
  if e[2]==1 and e[1]>=be:return e[1]
  if e[2]==2 and e[1]<=al:return e[1]
 if d==0:return qs(b,s,al,be)
 ms=gen(b,s)
 if not ms:return -9999+pl
 o='w' if s=='b' else 'b'
 a0=al
 be2=-10**9;bm=ms[0][0]
 # TT move first
 if e: 
  for z in range(len(ms)):
   if ms[z][0]==e[3]:ms[0],ms[z]=ms[z],ms[0];break
 for m,n in ms:
  v=-neg(n,o,d-1,-be,-al,pl+1)
  if v>be2:be2=v;bm=m
  if be2>al:al=be2
  if al>=be:break
 T[k]=(d,be2,0 if be2>a0 and be2<be else 1 if be2>=be else 2,bm)
 return be2
def best(b,s):
 ms=gen(b,s)
 if len(ms)==1:return ms[0][0]
 bm=ms[0][0]
 for d in range(1,11):
  N[0]=0
  try:
   bv=-10**9;cm=bm
   for m,n in ms:
    v=-neg(n,'w' if s=='b' else 'b',d-1,-10**9,10**9,1)
    if v>bv:bv=v;cm=m
   bm=cm
  except StopIteration:break
 return bm
def post(p,body):
 q=urllib.request.Request(U+p,data=json.dumps(body).encode(),headers={'content-type':'application/json'})
 try:
  with urllib.request.urlopen(q) as z:return json.load(z)
 except urllib.error.HTTPError as e:sys.exit(f'{p}: HTTP {e.code}')
def sq(i):return F[(i%4)*2+(i//4)%2]+str(i//4+1)
while True:
 g=post('/game',{})
 if g['status']=='done':break
 while g['status']=='your_move':
  b=list(g['position'].split()[0])
  s=g['position'].split()[1]
  mv=best(b,s)
  g=post('/move',{'game':g['game'],'move':''.join(sq(i)for i in mv)})
 print(f"game {g['game']}: {g['outcome']} by {g['reason']}",file=sys.stderr)
print(f"done: {g.get('wins')} won, {g.get('draws')} drawn, {g.get('losses')} lost",file=sys.stderr)
