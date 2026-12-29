# 38V · A signed area and the limits of a mean optical field

[Reader](fringe.md) · [Prior work](fringe-protocol.md) · [Controls and test](fringe-check.md)

## One-step hypothesis

Take one calibrated optical mode and a distinguished rotor result. On success the optical number decreases by exactly one. Other matter may keep a record. Purify all hidden degrees of freedom and include the success flag in the readout. The success contraction in this model is
$$
V|0\rangle=0,\qquad V|n\rangle=|n-1\rangle\otimes v_n\quad(n\ge1),
\qquad \|v_n\|\le1.
$$
Conversely every such sequence defines a contraction, since different output numbers are orthogonal. One can complete it by giving each input a failure amplitude $\sqrt{1-\|v_n\|^2}$ into orthogonal flagged states. Thus variations of the hidden vectors below are physically allowed as quantum operations. We have made no claim that a particular microscopic ring can realize all of them. In [38U](debit-proof.md) they are scalar amplitudes $b_n$.

Send a coherent pulse $|\alpha\rangle$ of known phase, $x=|\alpha|^2>0$. Reference all phases to the input and remove the known free rotation. Put $p_n(x)=e^{-x}x^n/n!$, $s_n=\|v_n\|^2$, $c_n=\langle v_n,v_{n+1}\rangle$ with conjugation on the left. Let $\rho_x$ be the reduced, **unnormalized** light state on success. The two observables are
$$
H(x)=\mathrm{Tr}\rho_x=\sum_{n\ge1}p_n(x)s_n,\qquad
F(x)=\frac{\mathrm{Tr}(a\rho_x)}{\alpha}
=\sum_{n\ge1}p_n(x)\sqrt{\frac n{n+1}}\ c_n .
$$
Indeed annihilation joins the outgoing numbers $n$ and $n-1$ with factor $\sqrt n$ and the input amplitudes obey $\alpha_{n+1}/\alpha_n=\alpha/\sqrt{n+1}$. This is the usual coherent-state moment formula specialized to a single step. No division by $H$ is needed. The coefficient bound $|c_n|\le\sqrt{s_ns_{n+1}}\le1$ implies $|F|\le1$. The normalizations, phase and work are distinct. Neither a field expectation nor its squared magnitude measures the withdrawn energy.

## Two settings

A common delay multiplies both $F$ values by the same unit complex number. The oriented area from the bright arrow to the dim one is
$$
W=\mathrm{Im}\big(F(1)\overline{F(6)}\big).
$$
For $v_n=r_n e^{i(\gamma+n\delta)}v$ with arbitrary $r_n\ge0$ and fixed unit vector $v$, all $c_n$ lie on the same ray, so $W=0$. This includes a bare step followed by any fixed delay and the control with amplitudes $|b_n|$. In fact zero area also holds for any collinear complex coefficients including sign reversals. A nonzero area rules out that class under common calibration. It cannot identify the mechanism, prove coherence or recover the [38U three-number phase](debit-phase.md).

For **all** pairs of positive brightnesses the converse about the line holds. If every area is zero and one $F$ is nonzero, rotate that value onto the real axis. Then the whole real-positive scan is real. The coefficients of the entire power series $e^x F(x)$ must be real in that frame. If the field vanishes identically, all $c_n$ vanish. This converse fails at any fixed finite list.

## Exact ambiguity for a finite list, even without hidden matter

For brightnesses 1 and 6 take unit success on every occupied number. Write $b_n=e^{i\phi_n}$, $\phi_1=0$, and set $\phi_{n+1}-\phi_n=\arcsin y_n$, where
$$
(y_1,y_2,y_3)=0.04\left(6\sqrt2,-14\sqrt{3/2},6\sqrt{4/3}\right)
$$
and the rest are zero. Compare this operation with its complex conjugate. The hit functions and all real parts of $F$ agree, and the imaginary parts are opposite with
$$
\mathrm{Im} F(x)=0.04 e^{-x} x(x-1)(x-6).
$$
Thus both observations coincide at the two tested brightnesses. At $x=2$ the field difference has magnitude 0.086615 rounded. The [computed phases](fringe-hidden.csv) give opposite clock-invariant angles of magnitude 1.50927 radians on inputs 1, 3 and 9. The same construction works for any finite list by using $x\prod_j(x-x_j)$, multiplying its coefficient of $x^n$ by $n!\sqrt{(n+1)/n}$ and choosing one small overall factor so every $|y_n|<1$. These are distinct operations even if one allows a common delay, since the increments eventually vanish while some earlier increments disagree.

Ill-conditioning persists beyond this example. A phase flip on every $b_j$ for $j>n$ changes only one neighboring coefficient. For $0<x\le X<n$ the field discrepancy is at most $2e^{-X}X^n/n!$ while the relative phase across that edge has changed by $\pi$. Thus bounded-brightness recovery of **all** phases has no uniform stability bound, even with unit success.

## Which complete scans fix the whole success operation?

An exact scan of $H,F$ on any open interval determines the diagonals $s_n$ and first off-diagonals $c_n$ by Taylor uniqueness after multiplication by $e^x$. The full optical map on success is fixed by the Gram matrix $\langle v_j,v_k\rangle$, since the input matrix unit $|k\rangle\langle j|$ acquires that coefficient and moves to $|k-1\rangle\langle j-1|$ for positive indices. The following is an elementary [matrix completion](fringe-protocol.md) criterion. It identifies this map only, leaving hidden realizations and the failure channel unspecified.

Discard zero-norm indices. The empty map is unique. Otherwise the compatible Gram matrix is unique **if and only if**

1. the surviving indices form a single interval of integers, possibly a singleton or an infinite tail, and
2. at most one edge of this interval satisfies $|c_n|<\sqrt{s_n s_{n+1}}$.

**Proof.** Normalize surviving vectors. A saturated edge makes its two vectors proportional with known relative phase by equality in Cauchy–Schwarz. Contract each consecutive run of such edges to one unit vector, retaining every known multiplier. With at most one unsaturated edge only one or two directions remain, and their mutual inner product is given. If there are two gaps of direction in the same interval, take three successive contracted vectors $u,v,w$ with $|\langle u,v\rangle|,|\langle v,w\rangle|<1$. Their components along $v$ are fixed. The perpendicular components of $u,w$ have positive known lengths, and their relative phase can vary freely in a common perpendicular line. This changes $\langle u,w\rangle$. Extend in both directions by choosing at each step the required parallel component and a fresh perpendicular component. With two disconnected intervals the same freedom holds across the break, even for singletons. A separable ancillary space suffices for a countable chain. Zero vectors contribute only forced zero entries. This proves necessity and sufficiency.

A local error estimate illustrates the qualification near saturation. Rephase each neighboring normalized overlap to a nonnegative value $r_j$ along a finite connected chain. Unit-vector differences then have norm $\sqrt{2(1-r_j)}$. By the triangle inequality any endpoint overlap in that gauge differs from 1 by at most $\sum_j\sqrt{2(1-r_j)}$. This requires actual bounds on the individual neighboring overlaps. The two brightnesses alone cannot provide them.

**Explicit hidden memory.** Take a common unit vector $e_*$ orthogonal to a tag basis and set $v_n=(e_*+e_{\mathrm{tag}(n)})/\sqrt2$. Tag either the entire positive number or just its parity. Both give $s_n=1$ and $c_n=1/2$ at all positive indices. Hence the count and mean wave agree for every brightness and reference phase. Yet $\langle v_1,v_3\rangle$ is $1/2$ with distinct tags and 1 with parity tags. On the positive superposition of one and three followed by a positive projection onto zero and two, the joint rates are 0.75 and 1. The example distinguishes a measurement of the mean field from full measurement of its distribution.
