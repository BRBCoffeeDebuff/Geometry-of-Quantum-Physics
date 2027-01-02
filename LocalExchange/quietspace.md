# 88Z · What an unseen energy level can hide

[Index](README.md) · [Prior work and test design](quietspace-protocol.md) · [Program](quietspace.py) · [Data](quietspace-data.csv) · [Power scan](quietspace-scan.csv) · [Checks](quietspace-trials.csv) · [Labels](quietspace-labels.csv) · [Replay](README.md#replay)

**A quiet channel can still send a message.** Imagine two settings of a switch that cost exactly the same energy. The switch travels with a light pulse. A second reader can identify the setting and repeat a previous reading, even though the pulse looks identical every time. Measuring only the light, or only the energy of the switch, misses the message.

With a **unique** lowest-energy state and a known gap to all alternatives, an energy measurement becomes useful. We can then put a limit on the variation that two agreeing readers could hide from an optical comparison. With several known levels we can find the exact limit at perfect repetition. The first surprising feature is that assuming the hidden and visible parts are independent gives an overconfident answer.

![The sharp full purity bound between two shortcuts, and a probability table reaching it](quietspace.png)

In the plot the three visible modes have measured purity .55. The unseen part has energies 0, 1 and 4 in units of its first gap. Its mean can be at most .20. The tight minimum full purity is **.344643**. A product model would give .374. Reducing the unseen system to a single purity number before using a [known sharp inequality](quietspace-protocol.md) guarantees only .336576. The table on the right reaches the exact limit with ordinary correlated labels.

## First try to evade the test

In [88Y](passedwave.md) the two copies had to include every signal reaching the second reader. A concrete counterexample uses a pulse of fixed energy $E_0$, a hidden switch with two degenerate zero-energy states, and two blank stores. On preparation $j$, a first nondestructive reader reports $x_j$, encoded in the switch. In the second reader let
$$
 |E_0\rangle|j\rangle|0,0\rangle\longmapsto
 |0\rangle|j\rangle|x_j,E_0-x_j\rangle,\qquad 0<x_j<E_0 .
$$
Use discrete store levels appropriate to the displayed amounts. Swap each initial vector with its destination and act identically on the complement. This is unitary and conserves the full bare energy and the label. For equally likely labels the optical purity is one and the hidden mean energy is zero. The two readings always agree, yet two independent first readings differ half the time. The switch directs a **partition** of the energy. It does not supply it. This is a genuine variable local transfer with a fixed total and a correlated first report. It would fail a measurement of the second store.

At any fixed finite resolution use as many degenerate states as there are desired bins. A classical rotor with a conserved position label and no position-dependent energy also allows a continuous label as an idealization. Perfect discrimination of an atomless continuum by ordinary density operators on a separable Hilbert space cannot be inferred from this construction. At zero tolerance [88Y](passedwave.md) would force full purity zero, impossible for a trace-one state. A finite-resolution imitation is enough to defeat a bare energy argument. Nothing here models resetting the switch for free.

## Sharp bound with a known spectrum

Let $\rho$ be the entire state reaching reader two, on $V\otimes B$. Let $V$ have known dimension $d\ge2$, visible purity $p=\mathrm{Tr}(\rho_V^2)$ with $1/d\le p\le1$, and let $B$ have $m$ known energy levels $0=h_1\le\cdots\le h_m$ listed with multiplicity. Impose only $\mathrm{Tr}(\rho_B H)\le E$ with $E\ge0$. The model allows entanglement. Define
$$
 a=\frac{1+\sqrt{(d-1)(dp-1)}}d,\qquad b=\frac{1-a}{d-1},
 \qquad w=(a,b,\ldots,b).
$$
Form a table $R$ with these row masses by the rule
$$
 R_{ij}=(c_i-t h_j)_+,\qquad \sum_j R_{ij}=w_i .
$$
Here $x_+=\max(x,0)$. Use $t=0$ when $E$ is at least the uniform mean of the hidden spectrum. Otherwise increase $t\ge0$ until $\sum_{ij} h_j R_{ij}=E$. Zero rows stay zero. A sufficiently large finite $t$ puts all the mass on ground levels. The energy varies continuously and cannot increase with the penalty. This rule uses reciprocal-energy units for $t$ and dimensionless probabilities for the cells.

**Theorem.** The smallest possible full purity is
$$
       F_d(p,E)=\sum_{ij}R_{ij}^2.
$$
The diagonal state with this table attains it. Therefore the probability $D$ of reports farther apart than twice the repeat tolerance obeys
$$
 D\ \le\ 1-F_d(p,E)+2\delta-\delta^2
$$
with [88Y's independent copies, complete reader input and repeat failure rate](passedwave.md). At $\delta=0$ this bound on report variation is sharp. Send a different orthogonal cell for every label, assign distinct values more than $2r$ apart and read the cell at the second device. Independent disagreement is one minus the sum of squared cell masses. This saturates a statement about reports. Realizing every such labeling as paid energy transfers would require appropriate physical stores.

### Why one large row suffices

Dephase in an eigenbasis of the visible marginal and an energy basis of B. This preserves both data and removes nonnegative squared off-diagonal terms from the purity. We need only minimize the squared entries of a probability table whose row masses $x_i$ satisfy $\sum x_i=1$, $\sum x_i^2=p$. Every such mass is at most $a$ because $p\ge x_i^2+(1-x_i)^2/(d-1)$.

For a fixed $t$ consider the penalized cost of one row of mass $x$,
$$
 f_t(x)=\min_{\substack{u_j\ge0\\\sum u_j=x}}\ \sum_j(u_j^2+2t h_j u_j).
$$
Completing the square, or transferring a small amount between two active entries, gives $u_j=(c-t h_j)_+$. All active marginal costs are $2c$ and inactive ones are at least that. Strict convexity gives the minimum. On a segment with $k$ active levels, $dc/dx=1/k$, so $f_t'(x)=2c$ and $f_t''(x)=2/k$. At a change of active set $c$ is continuous and $k$ increases. Thus $f_t'$ is continuous and concave, including simultaneous entries of degenerate levels. For $t=0$ the cost is quadratic.

This is the extremal spectrum of [Berry and Sanders, Theorem 1](quietspace-protocol.md) with non-strict piecewise curvature. Here is a direct check of the extension. For $a>b$, the quadratic tangent to $f_t$ at $b$ through its value at $a$ lies **below** $f_t$ on $[0,a]$. Indeed the second-order remainder divided by $(x-b)^2$ equals
$$
 \int_0^1(1-s) f_t''(b+s(x-b))\,ds ,
$$
which is smallest at $x=a$ since the curvature decreases. The formula holds across the finitely many corners by integration. At $b=0$ use a right derivative. Summing the quadratic uses just the first two power sums, which agree on $x$ and $w$. Equality holds on $w$, hence $\sum_i f_t(x_i)\ge\sum_i f_t(w_i)$. If $a=b$ the visible spectrum is forced already.

For any feasible table subtract at most $2t E$ from its penalized lower bound. The constructed table has exactly that energy cost whenever $t>0$, and at $t=0$ there is nothing to subtract. This proves both the bound and attainability. Existence of a suitable $t$ follows from the continuous row formula and comparing the optima at two penalties. Adding those two optimality inequalities shows the energy is nonincreasing. For $d=1$ use the single row $w=(1)$.

### If the visible dimension is unknown

There is a shorter dimension-free answer. Let $Q(u)$ denote the minimum purity of a **single** hidden distribution with mean energy at most $u$, obtained by the same one-row rule. Then
$$
  \mathrm{Tr}(\rho^2)\ \ge\ p Q(E/\sqrt p).
$$
To see this, let $A_j=\langle j|\rho|j\rangle_B$ be the positive diagonal blocks on V. Project them on the unit Hilbert–Schmidt vector $\rho_V/\sqrt p$ to get $z_j=\mathrm{Tr}(A_j\rho_V)/\sqrt p$. These nonnegative numbers sum to $\sqrt p$, and $z_j\le\mathrm{Tr} A_j$ by the operator norm bound $\|\rho_V\|_\infty\le\sqrt p$. Full purity is at least $\sum_j\mathrm{Tr}(A_j^2)\ge\sum_j z_j^2$. Normalize the $z_j$ to prove the claim. This is the infimum with unbounded visible dimension. Use the mass $a$ on a row with the optimal hidden distribution at $E/a$, and the remaining equal rows on a ground level. As $d$ grows, $a\to\sqrt p$ and the sum of the other squared masses vanishes. The one-row value is continuous by the finite filling rule.

With only a unique ground state and a gap $\Delta>0$, the ground block alone gives
$$
  \mathrm{Tr}(\rho^2)\ge(\sqrt p-E/\Delta)_+^2 .
$$
This also follows from the Schatten norm inequality of [Audenaert](quietspace-protocol.md). It is the sharp infimum without dimension or multiplicity information, by placing arbitrarily many levels at the first gap and taking the previous limit. A ground degeneracy $g$ divides the ground-block bound by $g$ by Cauchy–Schwarz. Unbounded degeneracy removes the guarantee.

## What would a measurement reject?

For $d=3$, hidden levels $0,\Delta,4\Delta$, a lower confidence limit $p=.90$ and upper limits $E=.05\Delta$, $\delta=.02$, the full purity is at least .810203. Thus $D$ is at most .229397. A lower confidence limit of .42 on the two-size disagreement would violate the model. If only the unique ground and gap were known, the upper bound would instead be .231969. The fine spectral information buys little in that regime. At $p=.55$ and $E=.39\Delta$, the gain over the two-purity reduction is about .0302 in the bound on disagreement. The two-level case already follows by combining the optimal hidden purity with [Morelli et al., Theorem 4](quietspace-protocol.md). At fixed population of a two-level ground state the aligned spectrum is the required one-large distribution. The higher-level examples show why this reduction can lose information.

In a predeclared finite-spectrum calibration randomize independent trials between visible swap, hidden energy assay, repeated reading and a comparison of two first reports. Keep all trials. Use 200,000 independent observations per statistic, with separate pairs for the swap and disagreement. Four one-sided Hoeffding limits have simultaneous coverage at least 95% with margin $\sqrt{\log(80)/400000}=.00331$ times each range. The ranges are 2 for swap, $4\Delta$ for energy and 1 for each rate. Add independent systematic bounds for omitted modes, imperfect comparisons, timing, wrong labels and scale drift before the stated test. Round confidence limits outward. A lower bound on visible purity suffices since mixing V towards the completely mixed state can reduce its purity without increasing full purity or changing the hidden energy. Likewise use an upper bound on energy. If the spectrum is unbounded, finite data alone cannot supply a distribution-free upper bound on mean energy. With a known unique ground one can instead bound the probability of being outside that ground directly and substitute it for $E/\Delta$ in the ground-block proof.

A null restricts the hidden-channel hypothesis at the chosen resolution. Test independent copies and audit every other resource available to the second reader. Quantum mechanics with arbitrary finite-dimensional states and the usual measurement rule is the comparator **and** the calculation. A classical table already attains the minimum. A real energy-conserving mechanism with further restrictions might do less.

## Independent checks

Run **python3 -B LocalExchange/quietspace.py**. Seed 88309. The 432 grid cases cover six spectra, three dimensions, four purities and six energy bounds. The hidden-only optimum followed by the prior two-marginal formula never exceeded the direct limit. The product ansatz sometimes did. A separate constrained quadratic minimization over all table cells at the proposed visible spectrum agreed within $5\times10^{-13}$ in 240 held-out tests. The same solver at 240 independently drawn spectra of matching purity and direct checks of 240 complex states yielded no violation beyond the registered tolerances. These are numerical cross-checks, with the optimality proof above carrying the universal claim.

**Decision.** The smallest useful physical check is a bound on the chance of leaving a **single** known quiet state in all unmeasured signals together. A mean energy bound can replace it when a unique ground and a gap are independently established. The result bounds information about a variable amount. It does not set an amount or show that a first report measured all of it.
