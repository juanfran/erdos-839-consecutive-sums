"""Periodic rows for a lower bound on the ordinary upper density in Erdős 839.
Run with Python 3.10+ and no dependencies. All arithmetic here is exact.
"""
from fractions import Fraction as Q
from math import gcd

U = (3, 9, 15, 33, 51, 63, 69, 87, 93, 111, 117, 129, 147, 165, 171)
V = (
    3, 8, 10, 11, 14, 18, 24, 30, 31, 32, 40, 42, 48, 52, 53, 73, 74,
    88, 92, 93, 96, 102, 105, 111, 112, 122, 125, 145, 161, 181, 187,
    191, 196, 197, 204, 210, 240, 246, 247, 250, 254, 256, 266, 267,
    291, 303, 310, 312, 313, 314, 316, 322, 324, 328, 329, 332, 334,
    337, 339, 350, 352, 361, 367, 368, 370, 385, 389, 395, 415, 431,
    451, 454, 464, 465, 471, 474, 480, 483, 484, 488, 502, 503, 523,
    524, 528, 534, 536, 544, 545, 546, 552, 558, 562, 565, 566, 568, 573,
)
P = (0, 1, 2, 5, 6, 8, 10, 11, 14, 15)
C = (0, 2, 6, 8, 9, 12, 13, 16, 19, 20, 23, 24, 26, 30)

def pair_holes(m, R):
    return tuple(sorted((u+v) % (2*m) for u, v in zip(R, R[1:]+(R[0]+m,))))

def complement(m, R):
    return tuple(i for i in range(m) if i not in R)

# Left endpoint, right endpoint, modulus, allowed residues. Intervals are
# closed on the left and open on the right, with coordinates divided by N.
ROWS = (
    (Q(1,6), Q(8,45), 192, U),
    (Q(8,45), Q(1,5), 12, (6,)),
    (Q(1,5), Q(2,9), 16, P),
    (Q(2,9), Q(1,4), 1, (0,)),
    (Q(1,4), Q(4,15), 3, (0,)),
    (Q(4,15), Q(8,27), 576, V),
    (Q(8,27), Q(3,10), 36, (0,3,15,16,19,35)),
    (Q(3,10), Q(1,3), 4, (1,2,3)),
    (Q(1,3), Q(2,5), 3, (1,2)),
    (Q(2,5), Q(4,9), 32, C),
    (Q(4,9), Q(1,2), 2, (0,)),
)
ROWS += tuple((2*a,2*b,2*m,complement(2*m,pair_holes(m,R)))
              for a,b,m,R in ROWS if a>=Q(1,4))

def require(test, *data):
    if not test:
        raise ValueError(data)

def verify():
    pos = Q(1,6)
    d = Q(0)
    for a,b,m,R in ROWS:
        require(pos==a<b and R and tuple(sorted(set(R)))==R, a,b,m)
        require(0<=R[0]<=R[-1]<m, m)
        d += (b-a)*len(R)/m
        pos = b
    require(pos==1 and d==Q(9407,17280), d)
    checks=0
    for a,b,m,R in ROWS:
        for k in range(2,6):
            # One representative per starting residue. Shifting that start
            # by m adds k*m to its sum. A hit modulo q is therefore possible
            # exactly when the residues agree modulo gcd(q,k*m).
            xs = [r+t*m for t in range(k) for r in R]
            sums = [sum(xs[i:i+k]) for i in range(len(R))]
            for c,e,q,T in ROWS:
                if max(c,k*a)>=min(e,k*b):
                    continue
                g = gcd(k*m,q)
                bad = {s%g for s in sums} & {r%g for r in T}
                require(not bad, a,c,k,g,bad)
                checks += 1
    print(f"PASS: {len(ROWS)} rows, {checks} intersecting triples, density {d}, gain {d-Q(13,24)}")

if __name__ == "__main__":
    verify()
