# Finite tests, a density limit and a larger block for consecutive sums

**Juanfran Alcántara · 20 December 2026**  
Research note for [Erdős 839](https://erdosproblemaday.com/problem/839) and the finite extremal function in [867](https://erdosproblemaday.com/problem/867). Prepared using OpenAI Codex (GPT-6). Unrefereed.

## Statements

Call a finite or infinite strictly increasing list of positive integers **valid** if no member is the sum of a run of at least two consecutive members. Since all terms are positive, every such representation would use only earlier members. We identify lists with their sets. Write

$$
H_A(X)=\sum_{a\in A,\ a\le X}\frac1a,\qquad
h(N)=\max_{B\subseteq[1,N]\ \mathrm{valid}} H_B(N), \qquad
f(N)=\max_{B\subseteq[1,N]\ \mathrm{valid}} |B|.
$$

The questions in [839](https://github.com/google-deepmind/formal-conjectures/blob/e93ae72c224b7bcab07254724846a14fb5a1ee9e/FormalConjectures/ErdosProblems/839.lean) ask whether every infinite valid list has (i) $\limsup a_n/n=\infty$, equivalently lower asymptotic density zero, and (ii) $H_A(X)=o(\log X)$. Changing $\le$ to $<$ has no effect on (ii). The second assertion implies the first by partial summation. **Both remain unresolved here.**

Our results are as follows.

1. Put $D=\limsup h(N)/\log N$ and let $s_0>2$ solve $\sum_{k\ge2}(k-1)k^{-s_0}=1$. Some single infinite valid list has upper logarithmic density at least $D/s_0$, even with any prescribed finite valid prefix. Thus (ii) is equivalent to the uniform finite statement $h(N)=o(\log N)$. We also give a test using only blocks in a fixed power range.
2. There is a computable real $L$ such that $f(N)/N=L+O((\log\log N/\log N)^{1/3})$. We give finite rational approximations with explicit error bounds. In particular the finite upper and lower limits coincide. By the transfer argument of [Yu, Theorem 2](https://doi.org/10.5281/zenodo.25100983), $L$ is the greatest ordinary upper density of a valid list. We include the short deduction.
3. We obtain $f(N)\ge (9407/17280)N-1900$ and hence $L\ge 9407/17280=0.54438657\ldots$. The increase over $13/24$ is $47/17280$. The construction uses a finite residue check supplied in [block.py](block.py).

The first two results are independent of any computation. The third uses only arithmetic on the displayed residue data. In particular, ordinary upper density in the third result cannot replace either density in the two questions.

## 1. Repairing a list

Deleting a point can create a new consecutive run. We bound all generations of this effect in a single weighted count. Yu's Lemma 1 traces rejected points back to an old prefix and gives a count proportional to $R^{2R}$ at scale ratio $R$. We will need polynomial dependence on $R$.

Fix $s>s_0$. The defining series for $s_0$ is continuous and strictly decreasing on $(2,\infty)$ with limits $\infty$ and $0$ at the two ends. Write

$$
b_s=\sum_{k\ge2}(k-1)k^{-s},\qquad q=\rho^s b_s<1
$$

for a fixed $\rho>1$ sufficiently close to one.

**Repair lemma.** Let $1\le M<N$. Partition $[M,N)$ into intervals, each of right-to-left endpoint ratio at most $\rho$, with $J$ internal cuts. Let $B$ be a candidate set of integers in this range. Assume that no sum of two or more consecutive members of $B$ **lying in the same interval** belongs to $B$, wherever the target is. Let $O$ be a finite valid prefix with sum less than $M$ and size $m$. Scan $B$ in increasing order and reject a point if it is already a sum of at least two consecutive retained points, counting $O$ as retained. If $E$ is the rejected set then the resulting list is valid and

$$
\sum_{x\in E} x^{-s}
 \le \frac{m\zeta(s)+J b_s}{1-q}\,M^{-s}. \tag{1}
$$

*Proof.* Every rejection has a witness in the final retained list, since later insertions are larger. The same observation gives validity. Choose one witness per rejection. Different rejected values cannot use the same witness.

- A witness meeting $O$ uses a nonempty suffix of it and the first $r\ge1$ new retained points. Its sum is at least $rM$, giving a total weight at most $m\zeta(s)M^{-s}$. A witness wholly in $O$ is too small.
- A witness using only new points and crossing a cut has at most $k-1$ possibilities for fixed cut and length $k$. Specify the number of terms before the cut. The weight over all cuts is at most $J b_s M^{-s}$.
- Otherwise all summands are in one interval. By hypothesis a previously rejected point $p$ lies strictly between the first and last summand. Charge the witness to one such $p$. At length $k$ at most $k-1$ retained runs straddle $p$, and each has sum at least $kp/\rho$. The weight charged to $p$ is at most $q p^{-s}$.

Adding and absorbing the last term proves (1). In particular $|E|$ is at most the right hand side times $N^s$, and $\sum_{x\in E}1/x$ is bounded by the right hand side times $N^{s-1}$. $\square$

A convenient explicit choice is $s=3,\ \rho=21/20$. Indeed $b_3\le\sum_{k\ge2}k^{-2}\le 1/4+\int_2^\infty t^{-2}dt=3/4$, so $b_3/(1-q)<6$.

### A finite criterion for logarithmic density

Fix $1-1/s_0<\alpha<1$. Choose $s>s_0$ close enough that $s-1-\alpha s<0$. Any valid block $B\subseteq[N^\alpha,N]$ can be appended to a fixed valid prefix for large $N$ with reciprocal loss $o(1)$, **uniformly in the block**. Indeed use (1) on $[N^\alpha,N+1)$ with geometric cuts of ratio $\rho$, so $J=O_s(\log N)$ and the loss is

$$
 O_s\left((m+\log N)N^{s-1-\alpha s}\right).
$$

Here $\rho$ is chosen as a function of $s$. The prefix is fixed while $N$ is chosen, and $N^\alpha$ eventually exceeds its sum.

Take $N$ along a subsequence realizing $D$. From a maximizer for $h(N)$ keep its final segment in $[N^\alpha,N]$. A final segment stays valid. Its reciprocal sum is at least

$$
 h(N)-h(\lfloor N^\alpha\rfloor)
 \ge ((1-\alpha)D-o(1))\log N,
$$

since the removed initial segment is valid and the definition of limsup gives the needed upper bound. Now choose $\alpha_j\downarrow 1-1/s_0$ and at step $j$ choose $N_j$ sufficiently far along the subsequence for the normalized error and the normalized repair loss each to be below $1/j$ for the current prefix. The union is valid, and at these cutoffs the upper logarithmic density is at least $D/s_0$. If $D=0$, simply extend the prefix by successively taking terms larger than the preceding total (and larger than zero). The opposite inequality, upper logarithmic density at most $D$ for every list, follows by truncation. This proves result 1.

More precisely, if $h_\alpha(N)$ denotes the maximum reciprocal sum of a valid set on $[N^\alpha,N]$, the same argument gives

$$
 (1-\alpha)D\ \le\ \limsup_N h_\alpha(N)/\log N
 \ \le\ \sup_A\limsup_X H_A(X)/\log X\ \le\ D.
$$

For the middle inequality, append maximizers along a subsequence for $h_\alpha$. Thus it suffices to test a single exponent, for example $\alpha=2/3$ (use $s<3$ sufficiently near 3). The loss estimate concerns joining blocks only. It does not bound the mass inside a block.


## 2. A computable limit for ordinary density

We compare a global optimum with an average of finite problems on several short intervals at once. The lower bound needs a consistent choice of which local solution to use at a point and at its integer multiples. Random priorities give this consistency after discarding a small fraction of rows.

### 2.1. The finite problems

Fix integers $K\ge2,\ l\ge1,\ W\ge1$. Let

$$
 F=\left\{\prod_{p\le K}p^{u_p}:0\le u_p<l\right\},
 \qquad d=|F|,\qquad G=\max F,
$$

where $p$ runs over primes and the exponents are integers. Call $g\in F$ interior if for every integer $2\le k\le K$ both $kg$ and $g/k$ belong to $F$. The noninterior fraction $\eta$ satisfies

$$
 \eta\le \frac2l\sum_{p\le K}\lfloor\log_p K\rfloor\le 2K/l. \tag{2}
$$

Indeed each exponent needs a margin $\lfloor\log_p K\rfloor$ at both ends, and the sum counts distinct prime powers at most $K$.

For $S\subseteq F$, let $P(S)$ be the largest total number of selected sites in the following finite problem. Row $g\in S$ has integer sites $0,\ldots,gW-1$. Whenever $g,kg\in S$ with $2\le k\le K$, the sum of any $k$ consecutive selected sites of row $g$ must be absent in row $kg$. There are no other conditions. In particular $P$ is computable by enumeration, monotone under adding rows (leave new rows empty), and at most $dGW$.

Define the rational number

$$
 T=T(K,l,W)=\frac{1}{dW}\int_0^1
 P(\{g\in F:1/K\le gt<1\})\,dt. \tag{3}
$$

The integrand is a step function with rational endpoints. We will prove

$$
 T-\eta-6K^3 d/W\ \le\ \liminf_N f(N)/N
 \ \le\ \limsup_N f(N)/N\ \le\ T+1/K. \tag{4}
$$

### 2.2. Upper bound

Use integer $N>KWG^2$ and the half-open band $I=[N/K,N)$. For nonnegative integers $j$, let

$$
 I_{jg}=[gjW,g(j+1)W),\qquad S_j=\{g\in F:I_{jg}\subseteq I\},
 \qquad T_N=\frac{1}{dN}\sum_{j\ge0}P(S_j).
$$

For fixed $j$, restrict a valid set to each of the full rows and translate by $-gjW$. A run in one row is consecutive in the original set, and the translations respect sums since $k(gjW)=(kg)jW$. Thus the total over these rows is at most $P(S_j)$. For each $g$ at most two partial intervals, each of length $gW$, were omitted from the band. Counting each point with multiplicity $d$ and allowing the low part and the endpoint $N$ gives

$$
 f(N)/N\le T_N+1/K+(2GW+1)/N. \tag{5}
$$

In fact

$$
 0\le T-T_N\le 2dGW/N. \tag{6}
$$

To see this, integrate in (3) on the grid $[jW/N,(j+1)W/N)$, extending by zero past 1. The rows present throughout a grid interval are exactly $S_j$. Only grid intervals with a row endpoint in their interior can contribute a discrepancy. There are at most $2d$ such intervals and the integrand before normalization is at most $dGW$.

### 2.3. Lower bound

For each $j$ choose a maximizing pattern on $S_j$ and translate it back. Give the finitely many relevant **indices $j$**, rather than individual rows, a uniformly random strict ordering. For every real $x\in I$ consider the $d$ candidates

$$
 j_g(x)=\lfloor x/(gW)\rfloor,\quad g\in F.
$$

They are distinct because for distinct $g,h$ the arguments of the floors differ by at least $x/(WG^2)>1$. Call the pair $(j,g)$ of the earliest candidate and its multiplier the owner of $x$. Even candidates with partial rows participate in this comparison. Select an integer $x\in I$ into $B$ exactly when its owner has $g$ interior, $g\in S_j$, and $x$ is selected by that translated row. At each point each multiplier wins with probability $1/d$. Before requiring interiority the expected count is $NT_N$. The expected cost of interiority is at most $\eta N$, so fix an ordering giving at least $N(T_N-\eta)$ points.

Cut $I$ at every internal grid boundary $gjW$ for every $g\in F$, and refine by the geometric cuts of ratio $21/20$ starting at $N/K$. These half-open cells have constant owner and there are at most

$$
 J\le dN/W+\lceil\log_{21/20} K\rceil
$$

internal cuts. Consider $k\ge2$ consecutive points of $B$ in a single cell, with average $z$ and sum $y=kz$. Suppose $y\in B$, so $k\le K$. Write the owner of $z$ as $(j,g)$ and that of $y$ as $(i,h)$. Both multipliers are interior. Hence $kg,h/k\in F$, and

$$
 j_{kg}(y)=j_g(z)=j,\qquad j_{h/k}(z)=j_h(y)=i.
$$

Each winning index thus competed at the other point. Both must be the same index, and distinctness of the candidates at $y$ forces $h=kg$. The source points are consecutive selected sites of the translated row because all intervening integers have the same owner and the entire row is eligible there. The target belongs to the translated row $kg$ of the same pattern. Subtracting the translations contradicts its defining constraint.

Apply the repair lemma with empty prefix, $M=N/K$, $s=3$. The repaired set has size at least

$$
 N(T_N-\eta)-6K^3\left(dN/W+\lceil\log_{21/20}K\rceil\right). \tag{7}
$$

Equations (5)–(7) give (4).

### 2.4. Error, computation and attainment

Take $l=K^2$ and $W=K^4d$. By (2) and (4), the gap between the upper and lower limits is at most $9/K$ for every $K$. Thus the limit $L$ exists, and $T-8/K\le L\le T+1/K$ gives an algorithm to enclose it with any requested accuracy. This is a computability result. The enumeration grows very rapidly.

Here $d\le K^{2K}$ and $G\le K^{K^3}$. For example, $N\ge K^{12K^3}$ ensures $N>KWG^2$ and makes each of $(2GW+1)/N$, $2dGW/N$ and $6K^3\lceil\log_{21/20} K\rceil/N$ at most $1/K$ (use $\lceil\log_{21/20}K\rceil\le 22K$). Taking $K=\lfloor(\log N/(12\log\log N))^{1/3}\rfloor$ for sufficiently large $N$ proves the stated rate.

For completeness, every valid infinite list has upper density at most $L$ by truncation. Given a fixed prefix, take a maximizer on $[1,N]$, discard terms below $N/K$, and use (1) with geometric cuts on $[N/K,N+1)$. For fixed $K$ and prefix, the number rejected is bounded independently of $N$. Choose $N$ large enough that the prefix sum is below $N/K$, the repair costs at most $N/K$ points and $f(N)/N\ge L-1/K$. Repeat for $K$ tending to infinity with growing cutoffs. The resulting valid list attains upper density $L$. This last argument follows Yu's transfer principle.


## 3. A periodic block with a larger density

We use the pattern from Coppersmith and Phillips, Table 1, as transcribed in Yu §2.2 as our starting point. The gain comes from admitting points below $N/5$. We change several other rows together. Each middle row generates exactly as many excluded pair-sum residues in its doubled interval as it has selected residues, so the two contributions cancel in the main term. We may therefore redesign the middle rows to make these same pair sums also account for longer runs.

### 3.1. Data

An interval $[a,b)$ in the table denotes $[aN,bN)$, and residues are those of the actual integers. In each row keep precisely the residues $R$ modulo $m$ indicated. The data below define the candidate set before repair.

| $a$ | $b$ | $m$ | $R$ |
|---|---|---|---|
| $1/6$ | $8/45$ | 192 | $U$ |
| $8/45$ | $1/5$ | 12 | 6 |
| $1/5$ | $2/9$ | 16 | 0, 1, 2, 5, 6, 8, 10, 11, 14, 15 |
| $2/9$ | $1/4$ | 1 | 0 |
| $1/4$ | $4/15$ | 3 | 0 |
| $4/15$ | $8/27$ | 576 | $V$ |
| $8/27$ | $3/10$ | 36 | 0, 3, 15, 16, 19, 35 |
| $3/10$ | $1/3$ | 4 | 1, 2, 3 |
| $1/3$ | $2/5$ | 3 | 1, 2 |
| $2/5$ | $4/9$ | 32 | 0, 2, 6, 8, 9, 12, 13, 16, 19, 20, 23, 24, 26, 30 |
| $4/9$ | $1/2$ | 2 | 0 |

The two longer lists are

```text
U = 3 9 15 33 51 63 69 87 93 111 117 129 147 165 171

V = 3 8 10 11 14 18 24 30 31 32 40 42 48 52 53 73 74
    88 92 93 96 102 105 111 112 122 125 145 161 181 187
    191 196 197 204 210 240 246 247 250 254 256 266 267
    291 303 310 312 313 314 316 322 324 328 329 332 334
    337 339 350 352 361 367 368 370 385 389 395 415 431
    451 454 464 465 471 474 480 483 484 488 502 503 523
    524 528 534 536 544 545 546 552 558 562 565 566 568 573
```

For each of the last seven rows add a row on $[2a,2b)$ modulo $2m$, keeping **all except** the residues

$$
 r_i+r_{i+1}\pmod{2m}\quad(1\le i\le h),\qquad
 R=\{r_1<\cdots<r_h\},\quad r_{h+1}=r_1+m.
$$

These $h$ sums are distinct modulo $2m$ because the successive sums increase strictly up to the first sum plus $2m$ one period later. The added rows partition $[1/2,1)$. Their missing density contributions cancel the contributions from $[1/4,1/2)$. The total size divided by $N$, up to $O(1/N)$ from endpoint rounding, is therefore

$$
 \frac12+\frac{15}{192}\left(\frac8{45}-\frac16\right)
 +\frac1{12}\left(\frac15-\frac8{45}\right)
 +\frac{10}{16}\left(\frac29-\frac15\right)
 +\left(\frac14-\frac29\right)
 =\frac{9407}{17280}.
$$

### 3.2. Why these rows work

For example, the new row $6\bmod 12$ has triple sums $18\bmod36$. Below $16N/27$ their residues must be covered by pair sums of the periodic extension of $V$. The pair need not lie inside the truncated row, since the top half omits these residues even near endpoints. At the same time every triple in $V$ must hit a hole above $4N/5$ created by the modulus-32 row. This is how we found $V$. In a periodic row, write $b$ for a selected site and $h,g$ for the gaps before and after it. The consecutive pair sums $2b-h,2b+g$ cannot skip a required mark $18\bmod36$ strictly between them. Also $3b-h+g$ must be a hole modulo 64. These are local transition tests on $(b\bmod576,h)$, so a cycle supplies a candidate. The first row uses a different search. All its sites are $3\bmod6$, and the fifth sums must hit the same holes modulo 64.

Here is the complete verification rule, independent of how the lists were found. A run with six or more terms has sum at least $N$. For each source row $(a,b,m,R)$, each $k=2,3,4,5$, and each target row $(c,e,q,T)$ with

$$
 \max(ka,c)<\min(kb,e),
$$

extend the sorted source residues by $r_{i+h}=r_i+m$. Put $u=\gcd(km,q)$. Check

$$
 \left\{\left(\sum_{j=0}^{k-1}r_{i+j}\right)\bmod u:1\le i\le h\right\}
 \cap \{t\bmod u:t\in T\}=\varnothing. \tag{8}
$$

The 26 intersecting triples all pass (8). The file [block.py](block.py) performs this entire calculation, including generation of the upper rows and independent summation of all 18 row densities. To justify the check, a run within a single source row is a segment of its periodic extension. Translating its first point by $m$ translates the sum by $km$, so equality to any integer in the target row would give a common residue in (8). The half-open intervals ensure the strict overlap test suffices.

Finally cut at all row boundaries and refine geometrically as in Section 2. A run contained in a single cell is in one row and has already been checked. The repair lemma with $M=N/6$, $s=3$ and empty prefix loses only $O(1)$ terms, since the number of cuts is bounded independently of $N$. Here is a sharper count using only the 17 original boundaries. For every rejected value choose a witness in the final retained list. If the run crosses a boundary, assign it to one such boundary as a root. Otherwise it straddles a rejected point by (8), and we choose one such point as its parent. A witness of length $k$ has cost $i=k-1$. There are at most $i$ possibilities per boundary or parent at this cost. The root is at least $(1+i)N/6$. A child of a rejected $p$ has at least one summand greater than $p$ and the remaining $i$ summands are at least $N/6$, so its value exceeds $p+iN/6$. Thus the chain terminates backwards, and its total cost is at most four since every value is less than $N$.

Starting at each boundary, the numbers of paths of costs 1 through 4 are bounded by $1,3,8,21$ respectively, using $a_0=1$ and $a_r=\sum_{i=1}^r i a_{r-i}$. At most $17\cdot33=561$ points are rejected. Each residue class in a row contributes its predicted count with an error less than one. There are $1339$ selected classes across the 18 rows (each doubled row and its source together contribute $2m$ classes). This proves the claimed error $561+1339=1900$ for every positive integer $N$, with no divisibility conditions. $\square$

## Context and sources

- P. Erdős, [Some of my forgotten problems in number theory](https://hrj.episciences.org/125/pdf), Hardy–Ramanujan Journal 15 (1992), 34–50, especially pp. 42–43.
- D. Coppersmith and S. Phillips, [On a question of Erdős on subsequence sums](https://doi.org/10.1137/S0895480193244139), SIAM J. Discrete Math. 9 (1996), 173–177. We used the block as reconstructed in Yu §2.2.
- Y. Yu, [An upper logarithmic density bound of 791062997/1250000000 for Erdős Problem #839](https://doi.org/10.5281/zenodo.25100983), preprint, 11 December 2026. See Lemma 1, Theorem 2, §2.2 and Section 10. Our weighted repair estimate develops the rejection argument there. The row constraints in Section 2 are related to Yu's multiscale tests. The priority ordering permits assembly in the reverse direction.
- C. Davis and OpenAI Codex, [Long dense intervals and the lengths needed in Erdős's consecutive-sum problem](https://github.com/1337isnot1337/solved-conjectures/blob/a62f5522b4893984045b9672925790c37d841258/research/erdos-839-consecutive-sums/geometric-blocks.md), especially Section 3 on propagation of deletions, and [Consecutive sums and a question of Erdős on reciprocal growth](https://itsdavis.com/solved-conjectures/results/erdos-consecutive-reciprocal-growth/reciprocal-growth/).
- [December 2026 review on Erdős Problem a Day](https://erdosproblemaday.com/day/839-consecutive-sums-reciprocal-growth-both-directions-refereed), including [DotCSV's construction](https://erdosproblemaday.com/submission/7beev2) and [upper bounds](https://erdosproblemaday.com/submission/u73rwx). Those estimates are not needed in the proofs above.

