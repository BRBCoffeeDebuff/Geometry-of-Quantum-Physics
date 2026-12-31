# 34Q · Which parts of the spectrum must be conserved?

[Physical example](joint.md) · [Precedents and protocol](joint-protocol.md) · [Solver](joint.py) · [Exact certificate](joint_certificate.py)

## 1. Three nested comparisons

Take two product coherent pulses, each with mean number one, with identical amplitudes $x(\omega)=2\sqrt{\omega}e^{-\omega}$ on the positive half-line. The alternative advances only the signal, multiplying its spectrum by $e^{-it\omega}$. No dephasing of the relative launch. Work in the cyclic spectral representation of the original vector for number and frequency occupations in both input ports. Under the original vector's probability measure the combined number $N$ is Poisson of mean two. Conditional on $N=n$, the $n$ frequencies are independent with density $w=4\omega e^{-2\omega}$ and each is independently marked signal or reference with equal probability. These rules follow by expanding the coherent vectors in the symmetric tensor powers. Ordering photon labels is only a way to integrate symmetric functions.

In this representation the original is the constant 1, and the alternative is $G=\exp(-itX)$ with $X$ the sum of frequencies marked signal. Define $S=\sum\omega_i$ and let $C$ be the unordered list of frequencies without port marks. Total color conservation means commutation with the spectral projections of the **combined** counts in every frequency band. It allows mixing the ports.

For a list $Z$ of commuting quantities, permit any effect commuting with their joint spectral projections. Perfect acceptance on the original forces identity on its entire cyclic subspace for $Z$ by positivity and commutation. Projection onto the subspace is itself allowed, since the space reduces those projections. Thus [the conditional projection calculation](energyref-proof.md) gives

$$
P_Z=\mathbb E|\mathbb E(G\mid Z)|^2 .
$$

Use $N$, $(N,S)$ and $C$ in order. More restrictions enlarge this subspace. With $c=(1+it/2)^{-2}$,

$$
\begin{aligned}
P_N&=\exp(2(|(1+c)/2|^2-1)),\\
P_{N,S}&\in[P_N,P_C],\\
P_C&=\mathbb E\left|\prod_{k=1}^N(1+e^{-it\omega_k})/2\right|^2
=\exp(\operatorname{Re}c-1).
\end{aligned}
$$

Indeed one factor is averaged per mark, then per independent frequency and finally over the count. The balanced splitter and vacuum detector attain $P_C$ by giving mean dark number $1-\operatorname{Re}c$. This also proves its optimality for a much wider class than passive mixers with the same copy. Treating the number-only answer as stationary would predict .496585 at unit shift and would mix unequal total energies. Conversely retaining the full frequency list while claiming to optimize over all joint operations wrongly predicts .594521.

## 2. Where the improvement begins

Write $B=\mathbb E(G\mid C)$. The exact improvement over the copy is

$$
P_C-P_{N,S}=\mathbb E\,|B-\mathbb E(B\mid N,S)|^2 .
$$

There is no improvement for $N\le1$. In the two-photon sector at fixed total $s>0$, the fraction $u=\omega_1/s$ has density $6u(1-u)$ by change of variables. With $a=ts/2$,

$$
B=e^{-ia}\cos(au)\cos(a(1-u))=
\tfrac12e^{-ia}\big(\cos a+\cos(a(2u-1))\big).
$$

This is nonconstant for every $ts\ne0$. The unconditional gain is strictly positive at every nonzero shift. For any spectrum supported on only two distinct frequencies, $N,S$ determine the unordered list, giving equality for all shifts. The same holds if there are no distinct occupied lists with equal count and sum, apart from null sets in the conditional distribution.

**An allowed extra operation.** Apply the balanced splitter first. The bright-only component of the shifted state is the original bright wavefunction multiplied by $B$. The remaining test projects each such component onto the original pattern at fixed $(n,s)$. Equivalently average $B$ over the division of $s$ at fixed $n$ and retain the squared modulus. This projection commutes with both totals, independently of the unknown shift. One can restrict the extra test to $n=2$ and even reject only one orthogonal mode there. In the original pair measure use

$$
f(u)=\sqrt{175/8}\,((2u-1)^2-1/5).
$$

The second and fourth moments of $2u-1$ are $1/5,3/35$, giving zero mean and unit variance for $f$. Its symmetry respects Bose exchange. Rejecting this mode removes $2e^{-2}\mathbb E_s|\mathbb E_u(fB)|^2$ from $P_C$. The unit-shift rate .59291439 nearly equals the complete two-photon improvement to .59289844. Every other sector is retained with the splitter rule.

**Coherence control.** On the bright pair let an inaccessible orthogonal flag record the Boolean $F$ that $\min(u,1-u)<1/4$. Tracing it out dephases two subspaces. Certain acceptance now requires accepting the original separately on both subspaces. Use $\mathbb E(B\mid N=2,S,F)$ in the bright pair, leaving every other sector at the splitter value. This gives .59410658. [A second control](joint-loss.csv) randomly bypasses the full extra comparison. With activation probability $v$ this gives exactly $vP_{N,S}+(1-v)P_C$.

## 3. Two integrations

For $n>0$, independent gamma frequencies have shape two and rate two. Their sum $s$ has shape $2n$ and rate two. The normalized vector of fractions has density proportional to $\prod u_i$ on the simplex, independent of $s$ by the Jacobian $s^{n-1}$. Summing the marks, $D=X/S$ is a mixture over $J\sim\mathrm{Binomial}(n,1/2)$. For $0<j<n$, the conditional density is beta with shapes $2j,2n-2j$. At the two endpoints it is an atom at zero or one. Thus for independent copies $D,D'$ at fixed $n$,

$$
P_{N,S}=\sum_{n\ge0}e^{-2}\frac{2^n}{n!}p_n,\qquad
p_n=\mathbb E_s|\mathbb E_D e^{-itsD}|^2
=\mathbb E_{D,D'}\operatorname{Re}(1+it(D-D')/2)^{-2n}.
$$

Use $p_0=1$. The last equality integrates $s$ exactly. [The code](joint.py) compares a Gauss–Jacobi rule on the pair of fractions to direct integration of the conditional amplitude with a Legendre rule on the beta mixture and a generalized Laguerre rule on the total. An independent two-photon calculation subtracts the average bright amplitude and squares the residual. [Refinement](joint-grid.csv) changes the Jacobi order, Laguerre order and number cutoff separately. On the unit shift, the two-node fraction rule misses by .00141. The 20-node calculation with 72 total-energy nodes for the other method agrees to $2\times10^{-14}$ or better on that shift. The omitted probability above 16 is less than $5.61\times10^{-11}$, which accounts for the small deficit at zero shift. These are deterministic errors.

## 4. A rational enclosure for the primary comparison

For $t=1$, expand the real kernel in powers of $h=D-D'$:

$$
\operatorname{Re}(1+ih/2)^{-2n}
=\sum_{r\ge0}(-1)^r {2n+2r-1\choose 2r}(h/2)^{2r}.
$$

For $1\le n\le16$ and $r\ge56$, successive absolute terms are reduced by a factor at most $(2n+2r)(2n+2r+1)/(4(2r+1)(2r+2))<1$. Truncations through 56 and 57 bound the kernel above and below for all $|h|\le1$. For $l\ge1$,

$$
\mathbb E D^l=2^{-n}\sum_{j=1}^n{n\choose j}
\frac{{2j+l-1\choose l}}{{2n+l-1\choose l}} .
$$

Expand each even difference moment by the binomial theorem using independence, including moment zero as one. The [certificate](joint_certificate.py) uses integers and rational arithmetic throughout. Bound $e^{-2}$ below by its Taylor sum through degree 39 and use it on both accepted and rejected retained mass for outward bounds. Bound $e^{-13/25}$ by degrees 39 and 40. After rounding outward the [enclosures](joint-certificate.csv) give

$$
.5896955246\le P_{N,S}\le .5896955247,\qquad
.0048250232\le P_C-P_{N,S}\le .0048250234 .
$$

## 5. Experimental caution

The [primary plan](joint-test.csv) uses $m=(P_C-P_{N,S})/2-.0005$ and $\lceil\log(100)/(2m^2)\rceil$ independent shifts per receiver for one directional comparison per ideal law. No other delays count as confirmatory comparisons. A slight original rejection of at most $\delta$ allows the weaker bound $(\sqrt{P_Z}-\sqrt{\delta})_+^2$ by [the fiber inequality](energyref-proof.md). At $\delta\simeq9.83\times10^{-6}$ the conservative color bound can no longer exclude the ideal joint value. This does not prove such leakage achieves the value.

A separate design tests the **color conservation bound** directly. Require no original rejections or unresolved originals in 5,298,315 independent attempts to put the exact one-sided binomial upper limit below $10^{-6}$ at .005 risk, with any uncertainty in that calibration independently covered. The resulting color floor is .59297944. With .0005 shifted bias and 2,031,451 independent shifts, reject color preservation for the calibrated copy if even the largest possible match fraction is below .591337484749. The cutoff is the midpoint between the conservative floor and .5896955247. Hoeffding gives at most .005 shifted risk, hence .01 combined by the union bound. Use this design instead of searching across several tests. A violation would call the color constraint, input or readout model into question. It would not establish that both total symmetries hold. The unrestricted comparison across the relative energy coordinate assumes arbitrarily capable processing. No bound on required interaction time or physical construction follows.

[Replay](README.md#replay) · [Plot script](joint_plot.py) · [Results](joint-data.csv)
