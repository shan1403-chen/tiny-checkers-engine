import time
INF=10**7
TT={}
ND=[0]
END=[0.0]

def dfs(b,s,i,path,out):
    r,c=divmod(i,8);p=b[i];f=0
    for dr in(-1,1):
        for dc in(-1,1):
            r2,c2=r+2*dr,c+2*dc
            if 0<=r2<8 and 0<=c2<8:
                j=(r+dr)*8+c+dc;k=r2*8+c2
                if b[j] and (b[j]>0)!=(s>0) and not b[k]:
                    f=1;nb=b[:];nb[k]=p;nb[i]=0;nb[j]=0;np=path+[k]
                    if abs(p)==1 and r2 in(0,7):out.append(np)
                    else:dfs(nb,s,k,np,out)
    if not f and len(path)>1:out.append(path)

def moves(b,s):
    cp=[]
    for i in range(64):
        if b[i] and (b[i]>0)==(s>0):dfs(b,s,i,[i],cp)
    if cp:return cp
    q=[]
    for i in range(64):
        p=b[i]
        if p and (p>0)==(s>0):
            r,c=divmod(i,8)
            for dr in((s,)if abs(p)==1 else(-1,1)):
                for dc in(-1,1):
                    r1,c1=r+dr,c+dc
                    if 0<=r1<8 and 0<=c1<8 and not b[r1*8+c1]:q.append([i,r1*8+c1])
    return q

def apply(b,m,s):
    nb=b[:];p=nb[m[0]];nb[m[0]]=0
    for a,z in zip(m,m[1:]):
        if abs(a-z)>9:nb[(a+z)//2]=0
    nb[m[-1]]=p
    if abs(p)==1 and m[-1]//8 in(0,7):nb[m[-1]]=2*s
    return nb

def ev(b,s):
    t=0
    for i in range(64):
        p=b[i]
        if not p:continue
        r,c=divmod(i,8)
        if abs(p)==1:
            a=r if p>0 else 7-r
            v=100+7*a+(8 if a==0 else 0)+(5 if 2<=r<=5 and 2<=c<=5 else 0)-(3 if c in(0,7) else 0)
        else:
            v=305+(8 if 2<=r<=5 and 2<=c<=5 else 0)-(4 if r in(0,7) or c in(0,7) else 0)
        t+=v if p>0 else -v
    return t*s

def qs(b,s,al,be,ply):
    ms=moves(b,s)
    if not ms:return -INF+ply
    if abs(ms[0][1]-ms[0][0])<=9:return ev(b,s)
    best=-INF
    for m in ms:
        v=-qs(apply(b,m,s),-s,-be,-al,ply+1)
        if v>best:best=v
        if v>al:al=v
        if al>=be:break
    return best

def okey(b,m):
    sc=0
    for a,z in zip(m,m[1:]):
        if abs(a-z)>9:sc+=10*abs(b[(a+z)//2])
    if abs(b[m[0]])==1 and m[-1]//8 in(0,7):sc+=50
    return sc

def neg(b,s,d,al,be,ply):
    ND[0]+=1
    if ND[0]&511==0 and time.time()>END[0]:raise TimeoutError
    key=(tuple(b),s)
    e=TT.get(key)
    if e and e[0]>=d:
        if e[2]==0:return e[1]
        if e[2]==1:al=max(al,e[1])
        else:be=min(be,e[1])
        if al>=be:return e[1]
    ms=moves(b,s)
    if not ms:return -INF+ply
    if d<=0:return qs(b,s,al,be,ply)
    ms.sort(key=lambda m:-okey(b,m))
    if e and e[3]:
        for x in ms:
            if x==e[3]:ms.remove(x);ms.insert(0,x);break
    best=-INF;bm=None;a0=al
    for m in ms:
        v=-neg(apply(b,m,s),-s,d-1,-be,-al,ply+1)
        if v>best:best=v;bm=m
        if v>al:al=v
        if al>=be:break
    TT[key]=(d,best,2 if best<=a0 else 1 if best>=be else 0,bm)
    return best

def find_move(b,s,tl=1.0):
    END[0]=time.time()+tl;ND[0]=0
    if len(TT)>400000:TT.clear()
    ms=moves(b,s)
    if not ms:return None
    if len(ms)==1:return ms[0]
    best=ms[0];d=1
    try:
        while d<=40:
            cb=None;bv=-INF;al=-INF
            for m in [best]+[x for x in ms if x!=best]:
                v=-neg(apply(b,m,s),-s,d-1,-INF,-al,1)
                if v>bv:bv=v;cb=m
                if v>al:al=v
            best=cb;d+=1
            if time.time()>END[0]:break
    except TimeoutError:pass
    return best

def start():
    b=[0]*64
    for r in(0,1,2,5,6,7):
        for c in range(8):
            if (r+c)%2==0:b[r*8+c]=1 if r<3 else -1
    return b

def mstr(m):return ''.join(chr(97+x%8)+str(x//8+1) for x in m)

if __name__=="__main__":
    b=start();s=1
    for _ in range(8):
        m=find_move(b,s,0.3);print(mstr(m));b=apply(b,m,s);s=-s
