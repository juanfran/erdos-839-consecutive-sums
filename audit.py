"""Independent audit of periodic rows. Data source is manuscript."""
from fractions import Fraction as Q
import re, math, random, runpy, pathlib
file = pathlib.Path(__file__).with_name('proof.md')
text = file.read_text(encoding="utf-8")
if not __debug__:
    raise SystemExit("Run without -O so assertions are enabled.")
rows=[]
for line in text.splitlines():
    if not line.startswith('| $1/') and not re.match(r'^\| \$\d+/',line): continue
    a,b,m,R = (s.strip().strip('$') for s in line.strip('|').split('|'))
    if R in ('U','V'): R=re.search(r'^'+R+r' = ([\d\s]+)',text,flags=re.M).group(1)
    rows.append((Q(a),Q(b),int(m),set(map(int,re.findall(r'\d+',R)))))
assert len(rows)==11
for a,b,m,R in rows[-7:]:
    xs=[i for i in range(-m,3*m) if i%m in R]
    hole={u+v for u,v in zip(xs,xs[1:]) if 0<=u+v<2*m}
    assert len(hole)==len(R)
    rows.append((2*a,2*b,2*m,set(range(2*m))-hole))
trial=runpy.run_path(str(file.with_name('block.py')))['ROWS']
assert rows==[(a,b,m,set(R)) for a,b,m,R in trial]
period=math.lcm(*(r[2] for r in rows))
assert period==1152
D=sum((b-a)*len(R)/m for a,b,m,R in rows)
print('Rows:',len(rows),'density:',D,float(D),'delta:',D-Q(13,24),'universal period:',period)
assert all(rows[i-1][1]==rows[i][0] for i in range(1,len(rows)))
assert rows[0][0]==Q(1,6) and rows[-1][1]==1
nchecks=nstarts=0
for i,(a,b,m,R) in enumerate(rows):
    xs=[x for x in range(6*period) if x%m in R]
    for k in range(2,6):
        sums=[sum(xs[u:u+k]) for u in range(len(xs)//6)]
        for t,(c,e,q,T) in enumerate(rows):
            if k*a>=e or k*b<=c: continue
            hits=[s for s in sums if s%q in T]
            print(f'{i+1:2d} k={k} -> {t+1:2d}',len(hits), 'hits',len(sums),'starts')
            assert not hits
            nchecks+=1
            nstarts+=len(sums)
print(nchecks,'triples', nstarts,'starts')
# direct check for several N, including all small N and integer boundary cases
def block(N):
    return [x for a,b,m,R in rows for x in range(math.ceil(a*N),math.ceil(b*N)) if x%m in R]
def greedy(xs,N):
    out=[]
    mark=set()
    for x in xs:
        if x not in mark:
            y=x
            for z in reversed(out):
                y+=z
                if y>=N: break
                mark.add(y)
            out.append(x)
    return out
def validate(xs,N):
    A=set(xs)
    for i,x in enumerate(xs):
        subtotal=x
        for j in range(i+1,min(i+6,len(xs))):
            subtotal+=xs[j]
            if subtotal>=N: break
            assert subtotal not in A, (N,subtotal,i,j)
rng=random.Random(222)
Ns=list(range(6,1001))+[rng.randrange(1001,100000) for _ in range(50)]+[17280,207360,1000000]
loss=[]
for N in Ns:
    xs=block(N)
    ys=greedy(xs,N)
    validate(ys,N)
    loss.append((len(xs)-len(ys),N))
print('Checked',len(Ns),'repaired blocks, max sample deletions and its N',max(loss))
print('Sum of row residue counts',sum(len(R) for a,b,m,R in rows))
