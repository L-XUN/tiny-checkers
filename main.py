import os
from json import dumps,loads
from urllib.request import Request,urlopen
U=os.environ["MAKEFUN_ENV_URL"].rstrip("/")
NT=24000000
N=[]
MI=[[-1]*32 for _ in range(32)]
for j in range(32):
    r=j//4
    f=(j%4)*2+r%2
    N.append([4*(r+a)+(f+b-(r+a)%2)//2 if 0<=r+a<8 and 0<=f+b<8 else -1 for a,b in((-1,-1),(-1,1),(1,-1),(1,1))])
for j in range(32):
    for d in range(4):
        m=N[j][d]
        if m>=0:
            t=N[m][d]
            if t>=0:
                MI[j][t]=m
def jp(bd,a,t,sd,k,p,out):
    b=list(bd)
    b[a]="."
    b[MI[a][t]]="."
    b[t]=bd[a]
    if k:
        ds=(0,1,2,3)
    else:
        if t//4==(7 if sd=="b" else 0):
            b[t]="B" if sd=="b" else "W"
            out.append(p)
            return
        ds=(2,3) if sd=="b" else (0,1)
    g=0
    for d in ds:
        m=N[t][d]
        if m>=0 and b[m]!="." and b[m].lower()!=sd:
            u=N[m][d]
            if u>=0 and b[u]==".":
                g=1
                jp(b,t,u,sd,k,p+[u],out)
    if not g:
        out.append(p)
def gen(bd,sd):
    st=[]
    cp=[]
    for j in range(32):
        c=bd[j]
        if c=="." or c.lower()!=sd:
            continue
        k=c<"a"
        ds=(0,1,2,3) if k else ((2,3) if sd=="b" else (0,1))
        for d in ds:
            m=N[j][d]
            if m<0:
                continue
            if bd[m]==".":
                st.append([j,m])
            elif bd[m].lower()!=sd:
                t=N[m][d]
                if t>=0 and bd[t]==".":
                    jp(bd,j,t,sd,k,[j,t],cp)
    return cp or st
def ap(bd,m):
    b=list(bd)
    b[m[0]]="."
    for x,y in zip(m,m[1:]):
        q=MI[x][y]
        if q>=0:
            b[q]="."
    e=m[-1]
    b[e]=bd[m[0]]
    if bd[m[0]]=="b" and e//4==7:
        b[e]="B"
    if bd[m[0]]=="w" and e//4==0:
        b[e]="W"
    return b
def ev(bd,sd,q):
    s=0
    for j in range(32):
        c=bd[j]
        if c==".":
            continue
        r=j//4
        if c=="b" or c=="w":
            p=r if c=="b" else 7-r
            v=100+3*p+(12 if p==0 else 0)
            for d in ((2,3) if c=="b" else (0,1)):
                m=N[j][d]
                if m>=0 and bd[m]==".":
                    v+=3
            s+=v if c=="b" else -v
        else:
            n=0
            for m in N[j]:
                if m>=0 and bd[m]==".":
                    n+=1
            v=170+3*n
            s+=v if c=="B" else -v
    if q>12:
        s=s*(40-q)//28
    return s if sd=="b" else -s
tt={}
KL=[None,None]
nodes=0
LIM=0
def A(bd,sd,q,ply,d,al,be):
    global nodes
    nodes+=1
    if nodes>LIM:
        raise StopIteration
    if q>=40 or ply>=400:
        return 0
    k=(tuple(bd),sd)
    e=tt.get(k)
    m0=None
    if e:
        if e[0]>=d:
            if e[2]==0:
                return e[1]
            if e[2]==1:
                if e[1]>al:
                    al=e[1]
            elif e[1]<be:
                be=e[1]
            if al>=be:
                return e[1]
        m0=e[3]
    ms=gen(bd,sd)
    if not ms:
        return -9999+ply
    cp=MI[ms[0][0]][ms[0][1]]>=0
    if cp:
        ms.sort(key=lambda m:-len(m))
    else:
        ms.sort(key=lambda m:0 if m==m0 else(1 if m in KL else 2))
    cq=0 if cp else q+1
    o="w" if sd=="b" else "b"
    a0=al
    b0=be
    bs=-99999
    bm=ms[0]
    for i,m in enumerate(ms):
        nb=ap(bd,m)
        if i:
            nd=d-1
            if d>2 and not cp and i>2:
                nd=d-2
            s=-A(nb,o,cq,ply+1,nd,-al-1,-al)
            if al<s<be:
                s=-A(nb,o,cq,ply+1,d-1,-be,-al)
        else:
            s=-A(nb,o,cq,ply+1,d-1,-be,-al)
        if s>bs:
            bs=s
            bm=m
        if s>al:
            al=s
            if not cp and m not in KL:
                KL.insert(0,m)
                del KL[2:]
        if al>=be:
            break
    tt[k]=(d,bs,0 if a0<bs<b0 else(1 if bs>=b0 else 2),bm)
    if len(tt)>250000:
        tt.clear()
    return bs
def go(bd,sd,q,ply,ms):
    global nodes
    nodes=0
    out=ms[0]
    k=(tuple(bd),sd)
    for d in range(1,64):
        try:
            s=A(bd,sd,q,ply,d,-99999,99999)
        except StopIteration:
            break
        e=tt.get(k)
        if e:
            out=e[3]
        if s>9000 or s<-9000:
            break
    return out
def post(p,b):
    r=Request(U+p,dumps(b).encode(),{"Content-Type":"application/json"})
    return loads(urlopen(r,timeout=30).read())
def nm(j):
    r=j//4
    return chr(97+(j%4)*2+r%2)+str(r+1)
used=0
while 1:
    a=post("/game",{})
    if a.get("status")=="done":
        break
    while a.get("status")=="your_move":
        p=a["position"].split()
        bd=list(p[0])
        sd=p[1]
        q=int(p[2])
        ply=a.get("plies",0)
        ms=gen(bd,sd)
        if len(ms)<2:
            mv=ms[0]
        else:
            B=(NT-used)//max(6,22*(24-a.get("game",1))-ply//2)
            LIM=3*max(1500,min(60000,B))
            mv=go(bd,sd,q,ply,ms)
            used+=nodes
        s="".join(nm(j) for j in mv)
        L=a["legal_moves"]
        if s not in L:
            s=L[0]
        a=post("/move",{"game":a["game"],"move":s})
