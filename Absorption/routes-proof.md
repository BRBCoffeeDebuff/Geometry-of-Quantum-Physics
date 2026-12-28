# 30S · A distance on two detector histories

[Example](routes.md) · [Literature and frozen test](routes-protocol.md) · [Transport solver](routes.py)

## The premise

The boundary events are $(i,s)$, gate i at laboratory time $t_i$ and site $s\in\{A,B\}$. Suppose two sites are separated by an effective length L, with a temporal conversion factor v of length per unit time. Define

$$
D((i,s),(j,r))=v|t_i-t_j|+L\mathbf1_{s\ne r}.
$$

This is a metric for distinct times and positive coefficients. It uses the apparatus clock, is invariant under its translations and reversal and under exchanging sites, and carries no Lorentz invariance claim. In particular v need not be the speed of light. A cross-site edge is an effective cost of an allocation between channels, with no physical route or travel time yet derived. Coincident times or L = 0 can collapse points.

Let the source measure have masses $p_i,1-p_i$ in energy units $E_*=\hbar\omega$ at the two events of each gate. For a proposed label word let the demand measure have one unit at each winning event. These are fixed energies, not the expectation values of unmeasured quantum occupations. Impose a closed block with no earlier credit or later debt. Choose a nonnegative matrix of shipments from source to demand with the given row and column sums. Minimize the sum of mass times D, then minimize over label words. Equivalently minimize them jointly. Work below in units $E_*L$ with $L>0$. The ratio $v/L$ requires independent specification. The cost has dimensions of energy times length before normalization. This is no derivation of an action or an optical phase.

## Exact two-gate calculation

Write p and q for the two A fractions, $d=v|t_2-t_1|/L$ and $h=\min(d,1)$. First cancel common mass at the same point. This is always possible at optimum. If supply at a demand point leaves for another point while a shipment enters from a third, replace the smaller amount by local settlement and a direct shipment between the other two points. The triangle inequality prevents a cost increase. Repeat. At each gate the remaining supply is at the losing site and the deficit at the winning site, in the same amount.

For two identical labels cross-site travel is unavoidable for each remaining amount. For opposite labels with respective deficits a,b, exchanging x between times **in both directions** costs $2dx$ and avoids $2x$ of spatial cost. Equal temporal flows follow from the balance at each gate. Optimize over $0\le x\le\min(a,b)$. Thus

$$
\begin{aligned}
C_{AA}&=2-p-q,& C_{BB}&=p+q,\\
C_{AB}&=|p+q-1|+2h\min(1-p,q),&
C_{BA}&=|p+q-1|+2h\min(p,1-q).
\end{aligned}
$$

The terms are continuous at all ties, including d = 1. Costs at p or q equal to zero or one follow without divisions. Equal-time d = 0 loses the ordering of opposite labels. With L = 0 every label can be funded without cost.

**Exhaustion of positive time prices.** At $0<d<1$, take $p=1/2$ and $0<q<1/2$. The unique minimum is AB. Its advantages over BA and BB are $2d(1/2-q)$ and $2q(1-d)$ respectively, and AA is dearer than BB. Reflect q to $1-q$. By exchange symmetry the unique minimum becomes BA. This changes the earlier observable for a later controlled input and violates [signal causality, Eq. (11)](routes-protocol.md). Ties in the first gain do no work in this proof. The strict inequalities persist on an open neighborhood of p.

For $d\ge1$ each label pays its own missing fraction. Minimizing separately gives the larger fraction in each gate, with ties free. The same conclusion holds with only forward shipments for **any** strictly ordered train. The first gate must consume all of its own supply because it needs exactly one unit. Remove it and repeat. No future or past bank is available. This rules out the specified minimum as a general derivation of independent Born statistics at any positive ratio. If instead a particle already carries the full energy to its chosen site, the physical input premise is removed.

## Stability, time reversal and the surface

At $p=.55,d=.25$, the first label is A below $q=.55$, B strictly between .55 and $14/15$, and A above $14/15$. At the two boundaries the minimizing words have different first letters. The [two settings](routes.md) have gaps .225 and .050 to the nearest competing word. At fixed d changing the two shares changes every cost by at most $|\Delta p|+|\Delta q|$, by moving the supply differences within each gate before the original plan and then reversing the comparison. At fixed shares the change is at most $2|\Delta d|$. The full error box costs at most .014 per word, leaving gaps at least .197 and .022 respectively. A departure from exact optimization smaller than .022 in these units cannot resolve the problem. This is an analytic bound on a continuum, independent of the corner checks.

Jointly reversing times and labels in their time order preserves cost. This symmetry is precisely why a two-sided optimization alone fails to distinguish a later query about an earlier event from a readable mark **already issued**. If a hologram is reconstructed only after the second pulse, it can display a global solution legally. It would be a different output at a different time. No general restriction on hidden future-dependent representations follows.

## Equal fractions over many gates

At equal halves the reduced supply and demand each have mass 1/2 per gate. After doubling, the shipment matrix is doubly stochastic, so by the Birkhoff–von Neumann theorem some minimizing plan is a permutation. Equivalently decompose into permutation matrices by successively subtracting perfect matchings in the positive support. Hall's condition follows by summing rows over any subset and bounding by the number of adjacent columns.

A shipment between gates with opposite labels costs their scaled temporal distance $d_{ij}$ per unit, and with equal labels costs $1+d_{ij}$. Take just those directed edges of the permutation from A-labelled gates to B-labelled gates. They form a disjoint partial matching. Do the same in the reverse direction. Charge each matching $d_{ij}$ per pair and $1/2$ per unmatched gate. Their **average** is the original half-mass permutation cost with the temporal surcharge of same-label edges deleted. Indeed the two orientations have equal numbers of edges, and every remaining edge costs at least a half. The cheaper matching therefore costs at most the permutation. Conversely each matching can exchange half a unit in each temporal direction on every pair and settle all unmatched gates locally. This proves equality of the minimum costs. It is a specialization of [matching with penalties](routes-protocol.md).

If labels are also free, simply choose opposite labels at each pair. With distinct ordered times and linear temporal distance there is a minimum using only adjacent pairs. Any crossing or nested pair of intervals can be shortened by pairing the two leftmost and the two rightmost endpoints instead. A pair enclosing an unmatched point can be shortened by using that point and freeing an endpoint. These operations strictly decrease cost. Thus with $V_0=0,V_1=1/2$,

$$
V_n=\min(V_{n-1}+1/2,\ V_{n-2}+d_{n-1,n}).
$$

For equally spaced even n at $0<d<1$, every optimal matching uses all adjacent pairs $(1,2),(3,4),\ldots$. Exactly $2^{n/2}$ words minimize, all with opposite labels in those pairs. This follows also for fixed-word optima attaining the global minimum, since they admit the same matching reduction. For $d\ge1$ all $2^n$ words cost $n/2$ at the minimum. There is then no preference over labels and no probability law. The path cost has changed since 30R. No store size is imposed here.

## First lock the record

Use independent pairs of pulses and one fresh fair external setting bit per block. Both instruments first receive or log the complete first flags and times in predeclared windows. Finalize the first gate, including no-click, both flags and any timing anomaly, before the random choice for the second splitter. Retain the entire second record too. With gap too short for this sequence the test is inapplicable. Reset all stores between blocks. The rule presumes those boundaries and a specified $v/L$, not a fitted scale chosen after the data.

An ideal single photon in one input and vacuum in the other gives A probability p and B probability $1-p$. A second independent preparation gives a product law. A classical random energy packet with those destination probabilities matches it. A classical continuous wave with simple linear intensity readout gives fractions, no assigned full unit. In the specified quantum counter comparison use the [30Q source and flags](balance-proof.md#the-observable-and-its-uncertainty) with the actual splitter probabilities. [All four outcomes](routes-flags.csv) give first A-bit probability .548046 including doubles. Include independent .0001 backgrounds, efficiency .997, the given vacuum and pair mixture and allow extra errors within the budget. For the transport model the first mark is a full local payment, requiring a calibrated report for that payment. Nonideal inputs may spoil a block and must be charged as such.

The indicator of agreement between the first raw A bit and a low later setting has expectation .5 for **any** locked first record independent of the later coin. In ordinary quantum mechanics even later trace-preserving processing of an entangled partner leaves earlier marginals unchanged by completeness. The proposed minimum gives 1 at the two nominal settings and throughout the stated distance and share box. Predeclare leakage, advance knowledge, source faults in either gate, setting errors, readout failures, recovery and timing exceptions to total at most .02 adverse agreement probability. Verify time ordering with independent clocks, audit blank and randomized dummy controls, characterize source occupation, splitter errors, counters and every path to the timing and recording apparatus. A fixed time window cannot be chosen in response to the later setting.

For 128 independent blocks [binomial tails](routes-test.csv) give probability below $7.81\times10^{-8}$ of 96 or more agreements at .52, and below $5.75\times10^{-27}$ of fewer than 96 at .98. These are upper bounds for the adverse endpoints, conditional on the budgets. An ordinary count challenges the second model, while an extreme high count first demands an audit of leakage, missing records, randomization and timing. Test marginals of all logged times, missed flags and coincidences for anomalies without selecting a subgroup. Those diagnostics carry no extra discovery claim. A single threshold does not test goodness of fit to every alternative. Including all four planned statistics in 30P–S still gives nominal family size below .00064 by summing the relevant bounds, plus simultaneous calibration failure risk. Physical calibration of a novel distance has not been supplied, so this is a conditional proposal.

[Run routes.py and routes_plot.py](README.md#replay). For 123 two-gate rows an independent rational calculation starts all supply at the second sink in the cost ledger and assigns the cheapest marginal amounts to the first until its demand is one. The result agrees exactly with the formulas. Full linear programming also checks forward transport, time reversal by the cost symmetry, exchange of sites, zero spatial distance and the tolerance corners. At held-out .43, .17 with .18 or .82 later split the winners are again AB and BA. The [train checks](routes-trains.csv) optimize the full source-to-sink matrix for every word on 27 grids including irregular and held-out cases, and independently solve the pairing and adjacent recurrence problems. Worst cost discrepancy below $10^{-15}$ versus $10^{-8}$ tolerance. No data-driven parameter or random solver seed.
