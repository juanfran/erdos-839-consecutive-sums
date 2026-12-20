# Erdős 839 · Consecutive sums

**Partial results, submitted for scrutiny. Both zero-density questions remain open.**

[Read the proof and the complete residue table](proof.md) · [Problem 839](https://erdosproblemaday.com/problem/839) · [Finite problem 867](https://erdosproblemaday.com/problem/867)

Consider an increasing list of positive integers in which no term is a sum of two or more consecutive earlier terms. Let $f(N)$ be the largest size of such a list in $[1,N]$.

* Testing whether every infinite list has logarithmic density zero reduces to a uniform finite question on $[N^{2/3},N]$. The proof bounds the loss incurred when joining blocks, including the new sums created by deletions.
* The ratio $f(N)/N$ has a computable limit. A random ordering of short intervals allows locally optimized patterns to be assembled consistently at several integer scales.
* A periodic construction gives $f(N) \ge (9407/17280)N-1900$. This raises the lower bound for the greatest **ordinary upper density** from $13/24$ to about $0.54438657$. The distinction between upper, lower and logarithmic density matters here.

The first two arguments are analytic. The third uses finite residue data. The proof credits [Coppersmith and Phillips](https://doi.org/10.1137/S0895480193244139), [Yu](https://doi.org/10.5281/zenodo.25100983) and related work.

## Reproduction

Run in this directory with Python 3.10 or later. These checks use only the standard library.

```sh
python -B block.py
python -B audit.py
python -B priority.py
```

[block.py](block.py) computes the density exactly and checks all 26 intersections via greatest common divisors. [audit.py](audit.py) reads the table from the manuscript, reconstructs all omitted residues and independently checks 11,572 starts over a period of 1,152. It also repairs and tests 1,048 sample blocks. Those samples illustrate the construction. The general boundary argument is in §3.2 of the proof.

[priority.py](priority.py) tests the ordering argument on a finite sample with K = 3 and evaluates the integral and its grid approximation for a small example. The proof in §2 works for arbitrary K.

To reproduce the search that found the two longest residue lists, use Python 3.10 with NetworkX 3.3 in an isolated environment.

```sh
python -m pip install networkx==3.3
python -B search.py
```

[search.py](search.py) tries subsets in the first interval and searches a directed graph of consecutive gaps for the second list. The checker accepts or rejects a proposed certificate independently of how it was found. No claim of global optimality is made.

## Provenance

Juanfran Alcántara directed the investigation. OpenAI Codex (GPT-6) developed the arguments, drafted the note and ran the computations. A separate GPT-6 Codex session, given the manuscript without the first session's assessment, conducted an adversarial review and wrote the independent audit. This is an unrefereed preprint with no claim of Lean verification or human review.

