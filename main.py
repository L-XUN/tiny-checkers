import json,os,urllib.request as R
F='abcdefgh';DS=((-1,-1),(-1,1),(1,-1),(1,1));O=('bB','wW');WD=((2,3),(0,1))
def S(j):return F[j%4*2+j//4%2]+str(j//4+1)
N=[];MI=[[-1]*32 for _ in range(32)]
for j in range(32):
 r=j//4;f=j%4*2+r%2
 N.append([-1 if not(0<=r+a<8 and 0<=f+c<8)else 4*(r+a)+(f+c-(r+a)%2)//2 for a,c in DS])
for j in range(32):
 for d in range(4):
  m=N[j][d]
  if m>=0 and N[m][d]>=0:MI[j][N[m][d]]=m
def J(bd,j,p,e,fw,out):
 ch=bd[j];hit=0
 for d in((0,1,2,3) if ch in'BW' else fw):
  m=N[j][d]
  if m<0:continue
  t=N[m][d]
  if t<0 or bd[m] not in e or bd[t]!='.':continue
  hit=1;c=bd[:];c[j]='.';c[m]='.';c[t]=ch
  if (ch=='b' and t>27)or(ch=='w' and t<4):out.append(p+[t])
  elif not J(c,t,p+[t],e,fw,out):out.append(p+[t])
 return hit
def M(b,s):
 o=O[s];e=O[1-s];fw=WD[s];out=[];st=[]
 for j in range(32):
  ch=b[j]
  if ch not in o:continue
  J(b,j,[j],e,fw,out)
  for d in((0,1,2,3) if ch in'BW' else fw):
   m=N[j][d]
   if m>=0 and b[m]=='.':st.append([j,m])
 return out or st
def mk(b,p):
 c=b[:];ch=c[p[0]];c[p[0]]='.'
 for i in range(len(p)-1):
  m=MI[p[i]][p[i+1]]
  if m>=0:c[m]='.'
 x=p[-1];c[x]='B' if ch=='b' and x>27 else 'W' if ch=='w' and x<4 else ch
 return c
def EV(b,q):
 s=0
 for j in range(32):
  ch=b[j]
  if ch=='.':continue
  g=1 if ch in'bB' else -1;r=j//4
  if ch in'bw':
   v=100+3*(r if g>0 else 7-r)
   if (r==0)==(g>0):v+=12
   m2=0
   for d in WD[g<0]:
    m=N[j][d]
    if m>=0 and b[m]=='.':m2+=1
   v+=3*m2
   if not m2:v-=60
  else:
   m2=0
   for d in range(4):
    m=N[j][d]
    if m>=0 and b[m]=='.':m2+=1
   v=170+3*m2
   if not m2:v-=90
  s+=g*v
 return s*(40-q)//28 if q>12 else s
class E(Exception):pass
TT={};K=[[],[]];H=[[0]*1024 for _ in range(2)];nodes=0;LIM=10**9
def A(b,d,a,be,s,pl,q):
 global nodes
 nodes+=1
 if nodes>LIM:raise E
 if q>39 or pl>399:return 0
 mv=M(b,s)
 if not mv:return -9999+pl
 cp=MI[mv[0][0]][mv[0][1]]>=0
 if d<1 and not cp:return EV(b,q)*(1-2*s)
 ex=1 if cp and len(mv)<2 else 0
 k=(tuple(b),s);o=TT.get(k);t=0
 if o:
  if o[0]>=d:
   if o[2]==0 or o[2]>0 and o[1]>=be or o[2]<0 and o[1]<=a:return o[1]
  t=o[3]
 if cp:mv.sort(key=len,reverse=True)
 else:
  kl=K[s];h=H[s];mv.sort(key=lambda m:(m!=t,m not in kl,-h[m[0]*32+m[-1]]))
 al=a;bm=0;bs=-10**9
 for i,m in enumerate(mv):
  nb=mk(b,m);nq=0 if MI[m[0]][m[1]]>=0 else q+1
  if i:
   dd=d-1+ex-(d>2 and not cp and i>2)
   v=-A(nb,dd,-al-1,-al,1-s,pl+1,nq)
   if v>al and dd<d-1+ex:v=-A(nb,d-1+ex,-be,-al,1-s,pl+1,nq)
  else:v=-A(nb,d-1+ex,-be,-al,1-s,pl+1,nq)
  if v>bs:bs=v;bm=m
  if v>al:al=v
  if al>=be:break
 fl=1 if bs>=be else(-1 if bs<=a else 0)
 TT[k]=(d,bs,fl,bm)
 if len(TT)>250000:TT.clear()
 if fl>0 and not cp:
  kl=K[s]
  if bm in kl:kl.remove(bm)
  kl.insert(0,bm);del kl[2:];H[s][bm[0]*32+bm[-1]]+=d*d
 return bs
def RT(b,s,d,q):
 mv=M(b,s);cp=MI[mv[0][0]][mv[0][1]]>=0
 if cp:mv.sort(key=len,reverse=True)
 else:
  kl=K[s];h=H[s];mv.sort(key=lambda m:(m not in kl,-h[m[0]*32+m[-1]]))
 al=-10**9;bm=mv[0]
 ex=1 if cp and len(mv)<2 else 0
 for i,m in enumerate(mv):
  nb=mk(b,m);nq=0 if MI[m[0]][m[1]]>=0 else q+1
  if not i:v=-A(nb,d-1+ex,-10**9,10**9,1-s,1,nq)
  else:
   v=-A(nb,d-1+ex,-al-1,-al,1-s,1,nq)
   if v>al:v=-A(nb,d-1+ex,-10**9,-al,1-s,1,nq)
  if v>al or not i:al=v;bm=m
 return bm
def B(b,s,q,gi,pl,NT,u):
 global LIM
 mv=M(b,s)
 if len(mv)<2:return mv[0]
 lm=max(10000,min(40000,(NT-u)//max(8,24*(24-gi)+60-pl//2)))
 ep=nodes+lm;LIM=nodes+2*lm;bm=mv[0]
 for d in range(1,30):
  try:bm=RT(b,s,d,q)
  except E:break
  if d>7 and nodes>ep:break
 return bm
U=os.environ['MAKEFUN_ENV_URL']
def Q(p,d):
 r=R.Request(U+p,data=json.dumps(d).encode(),headers={'content-type':'application/json'})
 with R.urlopen(r) as a:return json.load(a)
u=0
while 1:
 g=Q('/game',{})
 if g['status']=='done':break
 if g['status']!='your_move':continue
 t=g['position'].split();b=list(t[0]);s='bw'.index(t[1]);q=int(t[2]);n=nodes
 try:
  m=''.join(S(j) for j in B(b,s,q,g['game'],g['plies'],13000000,u))
  if m not in g['legal_moves']:raise E
 except Exception:m=g['legal_moves'][0]
 u+=nodes-n
 Q('/move',{'game':g['game'],'move':m})
