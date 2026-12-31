# 61D · Which clicks can a wave and a receiver with memory imitate?

[Index](README.md) · [Prior work and test design](ordering-protocol.md) · [Program](ordering.py) · [Data](ordering-data.csv) · [Checks](ordering-tests.csv) · [Replay](README.md#replay)

Suppose a counter can remember the whole pulse. The only thing we know about it is that adding light at any times cannot make it less likely to fire. What can we still predict?

Imagine two different polarizers and a third setting that lets both polarizations through to one counter. If opening the path can only give the counter more light at every instant, a pulse that would trigger either filtered setting would also trigger the open setting, using a common random threshold. That leaves five possible local patterns. Make the open path slightly dimmer than the polarizers at their best and **all eight patterns** become possible. Even a one-percent loss can undo the restriction if we know nothing about the steepness of the receiver response.

![Order changes at equality. In the example both analyzed choices cross threshold one in every time group while the open choice misses in the third group.](ordering.png)

This observation leads to an exact description of which binary records the classical model can produce. One direction is the familiar hidden-instruction argument. The other builds an explicit pulse for each allowed instruction, with the same counter throughout. It takes the failure of the [three-rate test for some receivers](profiles.md) to a precise limit.

## What is fixed

Each end selects one of $m$ settings. Their lists can differ. A choice $i$ presents to the receiver just one power history

$$
Y_i(s)=F(s)^\dagger H_i F(s),\qquad 0\preceq H_i\preceq I,\quad H_i\ne0.
$$

Here $F$ is a classical two-component amplitude. The matrices include all known losses up to the common receiver. This model requires the same time coordinates and fixed optics across a pulse, no temporal mixing and no other setting information at the receiver. The input with both polarizations open is a sum of powers. It requires a device insensitive to the polarization labels. The receiver reports one bit per gate and is monotone in the pointwise order of powers. Conditional on any shared hidden information, responses factorize locally and use one conditional law per side. The two settings are chosen independently of that information. There is no bound on temporal structure, maximal pulse energy or response gain.

Write $i\le j$ when $H_j-H_i$ is positive semidefinite. Equivalently, setting $j$ admits at least as much light as $i$ for **every** input polarization. Identify identical settings. A local instruction is a string of bits $b_i$ saying which choices would trigger the detector. Call it ordered if $b_i\le b_j$ whenever $i\le j$.

**Claim.** All attainable joint frequency tables are exactly the convex mixtures of pairs of ordered instructions. For an incomplete list of setting pairs take the restriction of that same set to the measured entries. In particular, if there are no comparisons between distinct settings in either laboratory, the allowed records are exactly the ordinary Bell-local binary tables. This is a statement about the full probabilities including misses. It does not require any setting-dependent selection of events.

## Proof

**Necessity.** Matrix order gives pointwise power order, and hence conditional probability order. For each hidden draw compare all local probabilities to one uniform random threshold per side. The two thresholds are conditionally independent. This coupling preserves all measured probabilities while making each sampled string ordered. This is the upper-set description of the [order polytope and ordinary local mixture](ordering-protocol.md). It also works for a partially polarized field described by a positive matrix in each slot.

**Sufficiency with a single receiver.** Use $m$ time groups indexed by $j$, each containing $m$ disjoint slots indexed by $i$. Choose an energy unit for the counter. It fires if **in every group some slot exceeds one unit**. This minimum of group maxima is monotone. Its rule, timing and threshold are fixed across all trials.

For any ordered string fill the slots as follows.

1. Leave column $i$ dark if $b_i=0$. For a row $j$ set $Q_j=H_j$ if $b_j=0$ and $Q_j=0$ otherwise.
2. For every remaining slot $(j,i)$ there is a unit Jones vector $v$ with $a=v^\dagger H_i v>b=v^\dagger Q_j v\ge0$. When $Q_j=0$ this follows from $H_i\ne0$. Otherwise $H_i\preceq H_j$ would contradict the chosen bits. An eigenvector with a positive eigenvalue of the difference suffices.
3. Put energy $2/(a+b)$ in that slot in direction $v$. Setting $i$ sees $2a/(a+b)>1$. If $j$ should be silent it sees $2b/(a+b)<1$ there.

Every firing choice passes in its own column in every row. Every silent choice fails throughout its own row. All zeros use darkness. Nonoverlapping smooth pulses of unit integrated shape suffice within slots. For a finite list the total energy is finite. If the smallest positive top eigenvalue among required differences is $\gamma$, $2m^2/\gamma$ energy units suffice. This loose estimate says nothing about fixed laboratory power or bandwidth limits.

Send the two appropriate pulses with the prescribed mixture probabilities, chosen before the settings. This gives every required joint cell. Even a continuous monotone response can replace the hard threshold on this finite construction, by interpolating across the smallest strictly positive gap. A bound on the slope independent of that gap would be additional physics.

A zero matrix requires separate treatment. With a counter silent on darkness its bit must be zero. If hidden dark triggers are allowed, a click at zero forces the all-ones string by monotonicity and can be supplied by that independent mechanism. A deterministic common law with no hidden randomness cannot give both decisions on darkness.

## Consequences and a failed shortcut

- For the six rank-one directions of [60Y](angles-filter.md), each at dim and full power, only copies on the same ray are comparable. A vector in the kernel of one projector but outside that of the other proves this. There are $3^6=729$ possible ordered strings per laboratory. The largest three-rate score is $1/2$, attained by agreeing on one sign per axis at both powers. The [earlier angle argument](motion.md) proves the same upper bound. Monotonicity alone leaves no additional geometric constraint across these distinct rays.
- For two distinct unit polarizers and an open bucket with matrix $I$, the five patterns are 000, 001, 011, 101 and 111 in that order of settings. If the polarizers transmit $w$ and the open bucket $q$, the five-pattern statement holds exactly for $w\le q$, assuming positive throughputs. For $w>q$ none of the three settings are comparable. The [old Clauser–Horne score](ordering-protocol.md) $J_{11}+J_{12}+J_{21}-J_{22}-J_{1O}-J_{O1}$ has maximum zero for the five patterns and two for the unrestricted eight, with $J$ the all-trial coincidence rate and $O$ the open choice. The latter maximum uses 110 at both ends.
- For $w=1,q=0.99$ the figure shows 110. In the third group each polarizer can pass a different slot at energy $2/1.99$, while every such slot gives the open bucket only $1.98/1.99$. An integrating receiver sees a different ordering. In 638 of the 729 reconstructed examples at 16% a threshold on integrated energy cannot read out the intended bits **from those same pulses**. This count does not exclude alternative pulses.

## Independent checks and limits

The [program](ordering.py) finds allowed patterns by trace and determinant. It synthesizes each one by complex eigenvectors and tests the complete input power array after every possible setting. It repeats the projections after a common complex unitary rotation. [Controls](ordering-tests.csv) include duplicates, full-rank effects and all 13 allowed strings of a seven-setting mixed example. All decisions pass with margin above $10^{-9}$ in threshold units. The [sweep](ordering-data.csv) includes equality. The first run failed an incorrect expectation of a free maximum of one. The explicit 110 pair gives two and exhaustive enumeration confirms the correction. No random sampling is involved.

The optical ordering premise is stronger than ordinary locality whenever it excludes patterns. Verify the complete matrix inequalities before inferring a hidden order from nominal throughputs. Polarization sensitivity, unmonitored temporal modes and path-dependent distortions can break it. Conventional quantum optics uses the same measured effects and the [symmetric-power rule](paired.md) for its count probabilities. The next check is to compare the two sets on the **same** nine pairs, with a statistical design for the old inequality.

**Simplicity.** For this question the entire classical pulse can be replaced by a partial order and a finite table. The artificial timing construction proves a limit of inference. It adds up to $m^2$ slots and a shared instruction distribution to explain one bit, giving no physical reason why that bit would occur or why it would carry a fixed action.
