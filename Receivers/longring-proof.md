# 32U · Exact threshold optimization

[What one means](longring.md) · [Known laws](longring-protocol.md) · [The orbital expansion](orbital-proof.md)

## What survives increasing the ring length?

Use a chiral wave of velocity $v$ on a circle of circumference $\ell$, angular spacing $\Omega=2\pi v/\ell$. The charge-one ground has one electron at level zero over the original sea. An electron added at level $n\ge0$ instead has excess energy $n\hbar\Omega$ over this charged ground. The allowed orbital input is an arbitrary superposition of these states, no original holes. Read out density oscillator numbers or swap every resolved mode into a distinct vacuum mode before counting. The swap is an extra interaction. The score measures **numbers only**, integrated over the entire state, with no time gate.

The full one-quantum probability at fixed $n>0$ is $1/n$ by [32Q](orbital-proof.md). At fixed positive excess energy as $\Omega\to0$, $n\to\infty$ and this probability goes to zero. Holding $n=1$ would give certainty but the energy of that single quantum tends to zero. For an arbitrary orbital the chance of exactly one in total with frequency at least $\omega_c>0$ is $\sum_{n\ge K}|\psi_n|^2/n\le1/K$, where $K=\lceil\omega_c/\Omega\rceil$. This remains true if the orbital changes with $\ell$. These are limits along finite systems. No assertion that the filled infinite-line state is a normalizable finite-boson vector is needed.

## A real counter can miss slow waves

Now resolve only $m\ge K$. Count one there even if other quanta occur at $m<K$. Let $A_n,B_n$ be the probabilities of zero and exactly one resolved, respectively, at grade $n$. The full joint occupation distribution has weights $\prod_m 1/(m^{k_m} k_m!)$ at $\sum m k_m=n$. As reviewed in the [literature](longring-protocol.md), this is precisely the cycle law of a uniform permutation of $n$ objects. A cycle of length $m$ represents one mode quantum at harmonic $m$. The generating function for a marker $y$ per resolved cycle and a formal grade variable $x$ is

$$
F(x,y)=\exp\left(\sum_{m<K,\ m\ge1}x^m/m+
 y\sum_{m\ge K}x^m/m\right).
$$

At $y=1$ it is $1/(1-x)$, verifying normalization. A way to see the recurrence directly is that the cycle containing object 1 has length $j$ with probability $1/n$ for $1\le j\le n$, since for each length there are $(n-1)!$ permutations. The remaining permutation is uniform. With $A_0=1,B_0=0$ and negative subscripts zero, subtract the resulting sums for successive grades to obtain

$$
A_n-A_{n-1}=-A_{n-K}/n,\qquad
B_n-B_{n-1}=(A_{n-K}-B_{n-K})/n .
$$

For $n<K$, $A_n=1$, $B_n=0$. For $K\le n<2K$ at most one long cycle fits, so $B_n=S_n=\sum_{m=K}^n1/m$ and $A_n=1-S_n$. A binary counter reports $1-A_n$, generally larger than $B_n$. A number measurement is diagonal in the occupation basis and different input grades have disjoint support. Thus every orbital or mixture gives a convex average of the grade probabilities. Optimizing a single grade suffices even for coherent superpositions.

## Finite global optimum, including equality

Let $j_*$ be the first $j\ge K$ such that $S_j\ge1/2$. This always happens by $2K-1$ since $S_{2K-1}\ge\int_K^{2K}dt/t=\log 2$. Then a first maximizing grade is

$$
n_*=K+j_*-1.
$$

Its successor is also optimal iff $S_{j_*}=1/2$. In particular $K=2$ allows grades 3 and 4. To prove global optimality we must rule out a later rise. For $j\ge2K-1$ the recurrence gives

$$
A_j=\frac1j\sum_{m=1}^{K-1}A_{j-m}\le\frac{K-1}{j}A_{j-K}.
$$

Marking the unique long cycle gives $B_j=\sum_{m=K}^j A_{j-m}/m\ge S_j A_{j-K}$ by monotonicity. Hence $B_j>A_j$ for $K>1$ in this range, since $A_{j-K}>0$ (all unit cycles suffice) and $(K-1)/j<1/2$. For $K=1$, $B_j=1/j$ and $A_j=0$ when $j>0$. Within the earlier range the sign is decided by $1-2S_j$. The increment formula proves the claim. For completeness the only equality is $K=j_*=2$. In any interval of consecutive denominators there is a unique member with the largest power of two dividing it. Two such members would enclose another divisible by the next power. Clearing the denominators with their least common multiple thus gives an odd numerator. A sum equal to $1/2$ requires an even denominator but no multiple of four in the interval. Therefore the interval lies in a triple $4r+1,4r+2,4r+3$ containing the middle member. For $r=0$ only 2 alone works. For $r=1$ the full sum is $107/210$ and all proper subintervals are below $1/2$. For larger $r$ the full sum is below $1/2$.

## Continuum maximum

As $K\to\infty$, Riemann sums give $j_*/K\to\sqrt e$ and $n_*/K\to u_*=1+\sqrt e$. Thus the optimal excess energy is about 2.649 times $\hbar\omega_c$. For $1\le u=n/K\le3$ in the limit, summing the increments gives

$$
B(u)=\log u-2\int_2^{\max(2,u)}\frac{\log(t-1)}{t}\,dt.
$$

For the second term, $S_{n-K}$ approaches $\log(u-1)$ uniformly on $[2,3]$ up to the rounding error at the endpoints. At $u_*$ the derivative vanishes. Finite global optimality and convergence on this compact interval imply the limiting maximum even if the allowed input grade is unbounded. Its value is **0.8284995068585** to the digits shown. Equivalently the probability at fixed $u$ is the difference between the limiting distribution functions for the second-longest and longest cycles at fraction $1/u$. This is already implicit in the known distributions. The calculation here gives a short finite optimization and the physical interpretation.

## Independent calculations and scope

[The solver](longring.py) determines the optimizing index with rational sums. The recurrence uses real floating point. [Enumeration](longring-enum.csv) checks it by integer partitions and every permutation through grade eight. The [continuum check](longring-limit.csv) separately maximizes $\int_1^u[1-\log(\max(1,u-x))]\,dx/x$ for $1\le u\le3$. This marks the unique long cycle and requires no long cycle in the remainder. The integrals agree to $10^{-11}$ and optimizing ratios to $10^{-7}$. [Finite sizes](longring-step.csv) include the held-out $K=37$. The [random control](longring-test.csv) draws full permutations independently. No grid points were treated as trials.

The optimum assumes a perfectly sharp high-pass counter and all higher modes available. A finite band, a frequency-dependent transfer coefficient, aliasing, inefficiency or saturation changes the count law. In particular losing one member of a pair can *increase* the number of singles. A passive frequency filter does not follow merely from winding a phase.
