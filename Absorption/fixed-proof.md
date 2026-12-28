# 30C · Optimal fixed gain on an integer energy span

[Read the example first](fixed.md) · [Screen and test contract](fixed-protocol.md) · [Immediate record theorem](sequence-proof.md)

## A matrix on the clock levels

Use the assumptions of 30B including strict immediate payment and independent uniform signs. Energies of the two components are $E,E+\Delta$. Write $r=(Q-E)/\Delta$. In gap units, fix any nonempty finite set $A\subset [0,W]$ for the clock, including all available initially empty levels. Only this store can take or supply energy. Define on the levels

$$
P_{yx}=\tfrac12\left[{\bf1}_{y=x-r}+{\bf1}_{y=x+1-r}\right].
$$

The [path proof](sequence-proof.md) used only conservation and immediate commitment. It applies with the new allowed steps and missing levels. In particular, after a prefix the energy of a column is fixed by its initial x and its colors. For each final y and frequency word there is at most one initial x. Every forbidden prefix removes that term. The same triangle bound and the two orthogonal pointer rotations give

$$
C_k(A,r)=\max_{\|z\|=1,\ z\ge0}\|P^k z\|^2=\|P^k\|_2^2,
\qquad
c(A,r)=\lim_{k\to\infty} C_k^{1/k}=\rho(P)^2 .
$$

Here $\rho$ denotes spectral radius. The last equality is the finite matrix spectral radius formula. A nonnegative Perron vector attains $\rho(P)^{2k}$ with the same preparation for every k, including in reducible cases with positive radius. The optimizing finite-k preparation can differ. This score allows both wrong answers and blanks. It is not the probability of correctness conditional on acceptance.

For rational $r=a/q$ in lowest terms, any connected component lies on one translate of the lattice with spacing $1/q$. Reindex from its least energy, padding holes and unused end levels with zeros. Its nonnegative matrices and their powers are bounded entrywise by those of the full grid $0,1/q,\ldots,\lfloor q W\rfloor/q$ on that index set. Norms and spectral radii cannot increase by deletion. Thus that grid is optimal for the given pair $(W,r)$. There can be ties. For irrational r a directed cycle of length l would require $lr$ to be an integer, so every fixed finite matrix is nilpotent. This conclusion need not hold if the number of levels is changed with k.

## The integer-span theorem

For $W=N$ a positive integer, over all finite level sets the **unique gain** maximizing the long-run factor is $r=1/2$, with

$$
\max_{A,r}c(A,r)=\cos^2\!\frac{\pi}{2N+2}.
$$

No uniqueness of clock design is asserted. If $r<0$ or $r>1$ all shifts are strictly one way and no infinite path exists. At 0 and 1 the diagonal is $1/2$ with triangular remainder, giving $c=1/4$.

For $0<r<1$, sort levels by fractional part f. Every step maps one class into exactly one possible next class, $f'=(f-r)\bmod 1$. Different classes cannot merge in a fixed number of steps. A class fits at most N levels unless $f=0$, which can fit $N+1$. Pad to all levels for each class to bound its norm. In increasing integer order a transition is a half-scaled bidiagonal matrix since the two destination indices differ by one. There are two cases.

* A transition touching class zero connects sizes $N+1$ and N. Before halving, the full matrix or its transpose adds adjacent entries. Its smaller Gram matrix has diagonal 2, neighbors 1. Sine vectors give norm after halving $\alpha=\cos(\pi/(2N+2))$.
* Between two nonzero classes the matrix is square of size N with diagonal and one neighboring diagonal. [30A](deposit-proof.md) gives norm at most $\beta=\cos(\pi/(2N+1))<\alpha$ after halving.

For $r\ne1/2$ inside this interval there cannot be visits to class zero one or two steps apart. In every three successive edges at least one joins nonzero classes. Thus for every finite k,

$$
C_k\le \alpha^{2k}(\beta/\alpha)^{2\lfloor k/3\rfloor},
\qquad c\le(\alpha^2\beta)^{2/3}<\alpha^2 .
$$

For $r=1/2$ choose levels $j/2$ for $0\le j\le2N$. Then P is half the adjacency of a path. The normalized vector proportional to $\sin((j+1)\pi/(2N+2))$ gives $Pz=\alpha z$. This attains the bound $\alpha^{2k}$ for all k among interior gains. More generally at $r=1/2$ and any W the full half-step grid gives $c=\cos^2(\pi/(\lfloor2W\rfloor+2))$. This is the familiar [bounded charge eigenvalue](fixed-protocol.md) with a factor of two for the coherent inputs and a square for probability.

## Checks on the interpretation

**Width.** At $W=4/3,r=1/3$ take five levels $0,1/3,2/3,1,4/3$. Starting at $2/3$, three words with one high color each return to that same level after three steps and none other do. The other two residue blocks of $(2P)^3$ are rank one with trace 3 (or use cyclic permutation of the three rectangular factors). Hence $c=(3/8)^{2/3}>1/2$, whereas the half-step grid still has only three levels and $c=1/2$. This breaks the extension to every span. It does not establish the global maximum at that width.

**Calibration stability of the short test.** At $W\le1.10$ only fractional classes in $[0,.10]$ can have two levels. For $.47\le r\le.53$ two such classes cannot be consecutive. Every step therefore has at most two entries of size $1/2$ in each transition block. Its norm is at most $1/\sqrt2$. This proves $C_3\le1/8$ despite the extra width and common gain uncertainty. A full half-step clock with four levels at nominal payment gives $\cos^6(\pi/5)$.

**Unheralded return.** For the midpoint sine state the conditional correct vector is exactly proportional to the original. At $N=1$ its input amplitudes are $(1/2,1/\sqrt2,1/2)$. At the wrong report the relative sign of the two color terms reverses. The two outside entries are opposite and the middle vanishes, with squared norm $1/4$. Thus a wrong report leaves a clock orthogonal to the original. On sign-averaged accepted trials the original-state fidelity is only $2/3$. If a herald could identify every correct answer while retaining this exact state and paying the same gain, [30A](deposit-proof.md) would exclude it under the closed assumptions. Requiring zero wrong complete strings needs all $k+1$ input energies in one sector, impossible for $k>W$ by [30B](sequence-proof.md).

**Physical units.** Changing E by a common carrier shift changes the optimal Q by that shift, holding $\Delta$ fixed. With a different target such as maximizing single-pulse accuracy the endpoint can win. The construction estimates no action constant. It already uses $E=\hbar\omega$ and $\Delta=\hbar\,\delta\omega$ if interpreted optically.

## Reproduction

[Code](fixed.py) constructs the full graph with rational arithmetic for indexing, independently multiplies smaller matrices around one residue cycle and checks direct finite powers. Across [450 settings](fixed-data.csv) the largest spectral discrepancy was below $2.1\,10^{-12}$. The [controls](fixed-control.csv) include 840 direct evolutions at two carriers, propagating the two possible meter labels and all failures at each step, and 80 sparse spectrum checks in the calibration interval. The largest direct probability residual was below $2.1\,10^{-15}$. [Irrational offset](fixed-detune.csv) uses integer pairs in the basis $1,\sqrt2-1$ for exact matching. Its 16-level graph has no surviving 15-step walk. There is no sampling error in those deterministic matrix comparisons. [Versions, tolerances and seeds](README.md).
