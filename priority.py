"""Spot tests of transport with arbitrary priorities and partial rows; exact toy integrals."""
from fractions import Fraction as Q
import random,itertools,functools,math
if not __debug__:
    raise SystemExit("Run without -O so assertions are enabled.")
rng=random.Random(41411)
K=3
def group(l):
    return sorted(2**i*3**j for i in range(l) for j in range(l))
F=group(4)
G=max(F)
W=7
N=K*W*G**2+1
interior=set(g for g in F if all(k*g in F and g%k==0 and g//k in F for k in range(2,K+1)))
print('Transport setup',K,W,N,F,interior)
def candidates(x_2):
    D={x_2//(2*g*W):g for g in F}
    assert len(D)==len(F)
    return D
def full(j,g):
    return K*g*j*W>=N and g*(j+1)*W<=N
count=both=partials=single=0
for rep in range(3):
    rank=list(range(N//W+2))
    rng.shuffle(rank)
    for x2 in range((2*N+K-1)//K,N):
        C=candidates(x2)
        D=candidates(x2*2)
        i=min(C,key=rank.__getitem__)
        j=min(D,key=rank.__getitem__)
        g=C[i]
        h=D[j]
        if g in interior and h in interior:
            assert i==j and h==g*2
            both+=1
        if g in interior or h in interior: single+=1
        if not full(i,g) or not full(j,h):
            partials+=1
        count+=1
print('Priority tests',count,'both interior',both,'either interior',single,'partial winners',partials)
F=group(2)
W=1
d=len(F)
G=max(F)
@functools.cache
def P(S):
    sites=[(g,u) for g in S for u in range(g*W)]
    for size in range(len(sites),-1,-1):
        for chosen in itertools.combinations(sites,size):
            pat={g:[u for h,u in chosen if g==h] for g in S}
            if all(sum(pat[g][i:i+k]) not in pat[g*k] for g in S for k in (2,3) if g*k in S for i in range(len(pat[g])+1-k)):
                return size
def mask(t):
    return tuple(g for g in F if 1<=K*g*t and g*t<1)
bounds=sorted({Q(0)}|{Q(1,u*g) for u in (1,K) for g in F})
T=sum((b-a)*P(mask((a+b)/2)) for a,b in zip(bounds,bounds[1:]))/(d*W)
print('Toy integral',T)
for N in range(K*W*G**2+1, 1500):
    TN=Q(sum(P(tuple(g for g in F if full(j,g))) for j in range(N//W+1)),d*N)
    assert 0<=T-TN<=Q(2*d*G*W,N)
print('Integral grid passed')
