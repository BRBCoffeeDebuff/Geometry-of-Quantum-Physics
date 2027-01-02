# 65I · An internal direction improves the sustained comparison

[Index](README.md) · [Prior work and test design](relaylimit-protocol.md) · [Program](relaylimit.py) · [Data](relaylimit-data.csv) · [Search](relaylimit-search.csv) · [Trials](relaylimit-trials.csv) · [Rational certificate](checks/relay_bound.py) · [Replay](README.md#replay)

We tried to prove that one exchange angle was all that a two-level memory needed. **That guess failed.** Give each of the same two energies two internal states. An exactly specified receiver now gets 69.317% of successive phase comparisons right, compared with 69.245% for the best repeated angle. The extra state changes how amplitudes can combine while leaving the available energy levels alone.

The improvement is small, about seven hundredths of a percentage point. The useful lesson is that an energy diagram by itself can miss part of the memory. We also tightened the ceiling. With arbitrary finite internal memory and feedback the long-run mean accuracy cannot exceed **70.20%** under the model below. The exact optimum is open.

![Two coherent internal directions slightly outperform the repeated angle. An upper bound for arbitrary memory decreases toward .404 in contrast units.](relaylimit.png)

## The comparison

Use [65H's](nextsign.md) independent secret signs, stationary initial memory, immediate answers and deposits, two available residual energies and no phase supply or later access to the meters. Each incoming band offset is carried away in the current energy receipt. The receiver can keep energy-degenerate classical or quantum information. Unused degrees of freedom, including control signals, cannot bring in extra energy coherence. Charge the sign comparison $V_i=\mathbb E[S_{i-1}S_iY_i]$ at the later pulse $i$. Accuracy is $(1+V_i)/2$.

**The simpler family.** Take the same angle for both middle inputs on a given pulse, with any schedule fixed in advance. For the elementary [65H instrument](nextsign.md), let $q_i=\sin^2\theta_i$. Without feedback the contrast is $\sqrt{q_{i-1}q_i(1-q_i)}$. Cauchy–Schwarz bounds its average by
$$
 \sqrt{\overline{q_{\rm previous}}\,\overline{q(1-q)}}
 \le \sqrt{\overline{q_{\rm previous}}\,\bar q(1-\bar q)}.
$$
The two means of $q$ differ by at most $1/(n-1)$. Maximizing the limit gives $2/(3\sqrt3)$ at $q=2/3$. This rules out improvement by merely varying that angle with the slot number.

## A small counterexample

Let a two-dimensional register have zero energy splitting. Initially the level is 0 or 1 with equal probability and the register is independent with density $R$. In the register basis use
$$
 B=\frac1{\sqrt{137}}\begin{pmatrix}6&10\\0&1\end{pmatrix},\qquad
 K=\frac1{\sqrt{137}}\begin{pmatrix}10&-6\\1&0\end{pmatrix},\qquad
 R=\frac1{137}\begin{pmatrix}136&10\\10&1\end{pmatrix}.
$$
$R$ has trace one and positive determinant. Take the same pointer convention as 65H. Previous level 0 writes the symmetric sign vector and previous level 1 the antisymmetric one. When the input band equals the level, transfer the band energy to the meter and leave the register untouched. When they differ, the component retaining the previous level has register map $B$, while the component exchanging the level with the input has map $K$. In both cases the meter gets the other member of the energy pair.

The map is isometric since $B^\dagger B+K^\dagger K=I$ and opposite middle columns have orthogonal pointer vectors. No register energy is required. Each pulse is completely absorbed. Averaging over signs, both level blocks remain $R/2$ because $BRB^\dagger+KRK^\dagger=R$. Conditioned on the latest positive sign the off-diagonal level block equals
$$
 X=(KR+RK^\dagger)/4.
$$
Indeed one starting level supplies $KR/4$ on the low receipt and the other supplies $RK^\dagger/4$ on the high receipt. The negative sign reverses $X$. Contracting with the next signed pointer gives
$$
 V=\Re\operatorname{tr}[(K^\dagger B+B^\dagger K)X]
   =\frac{84875}{137^{5/2}}=.3863477340\ldots
   > 2/(3\sqrt3).
$$
This holds for every pair. The [exact check](checks/relay_bound.py) uses integer matrix products and compares squared positive quantities. Reading this particular internal register in its displayed basis after every step lowers the late contrast to .37144. That control does **not** exclude a different classical feedback strategy.

## An upper bound for all the allowed memories

The following relaxation uses a fact about each newly written phase which the [three-pulse argument](nextsign.md) discarded. Before a pulse, after averaging over secret signs, the accessible state is diagonal between levels. Resolve it mathematically into pure vectors each at a definite old level $k$. Neither receiver nor experimenter needs the label of this decomposition.

For each such vector, draw the positive-sign output as a pair of groups.

1. Input band $k$ is forced to give receipt $k$ and leave level $k$. The opposite band can also give that receipt, with amplitude norm $g\in[0,1]$, leaving level $1-k$. These two pieces form a coherent pair with norms $1/\sqrt2,g/\sqrt2$.
2. The opposite band giving the other receipt leaves level $k$ with mass $(1-g^2)/2$. This part carries no relative sign on its own.

The negative-sign output is related by level sign reversal. Keep a purification of unresolved degrees within each receipt when taking vector norms. In a direct integral over spectral offsets one can instead include the offset in the decomposition. The measured receipt separates the two groups. We can keep inaccessible registers in the mathematical extension and act trivially on them. Any later compulsory dephasing or discarded pointer only restricts the allowed operations. Thus the decomposition bounds arbitrary histories, including a memory correlated with earlier reports.

Assign value $g$ to the whole normalized group of three pieces just described. Let $G_i$ be the mean of these values after pulse $i$. On pulse $i+1$, let $\sin a$ be the exchange norm on the smaller coherent component's normalized direction for the next opposite input and $\sin b$ that on the larger one's direction. Both angles are in $[0,\pi/2]$. A zero component may use any angle. The [two-receipt overlap](tworeceipts.md) bounds the contribution to contrast by
$$
 \tfrac12 g\sin(a+b) .
$$
To form the next decomposition, average over the preceding sign. The two component weights are now $g^2/2$ and $1/2$. Each acts as a new definite-level input with exchange norm $\sin a$ and $\sin b$ respectively. The leftover weight can write at most one unit of the new value. Hence this group's contribution to $G_{i+1}$ is at most
$$
 \tfrac12[g^2\sin a+\sin b+1-g^2].
$$
This step gives the leftover component its best possible use, even if the apparatus cannot identify it. We only claim an upper bound.

Take $\lambda=.383$. For all $a,b,g$ in the stated ranges,
$$
 F=\tfrac12[g\sin(a+b)+\lambda(g^2\sin a+\sin b+1-g^2-2g)]<.404 . \tag{1}
$$
Thus $V_{i+1}+\lambda(G_{i+1}-G_i)\le.404$. Summing leaves only the endpoints and $0\le G_i\le1$, so
$$
 \boxed{\frac{\sum_{i=2}^n V_i}{n-1}\le .404+\frac{.383}{n-1}.}
$$
This improves the large-block bound .440043 from disjoint pairs of comparisons. One may still use the smaller earlier bound at short lengths.

**Certificate of (1).** Maximize the terms depending on $b$ by the length of the two-vector with entries $g\cos a+\lambda,\ g\sin a$. Bound that length using $\sqrt u\le (u+z^2)/(2z)$ at any $z>0$. The remaining linear combination of $\cos a,\sin a$ is bounded by another two-vector length. This gives
$$
 2F\le (g^2+\lambda^2+z^2)/(2z)+g\lambda\sqrt{z^{-2}+g^2}
        +\lambda(1-g^2-2g).
$$
The program finds a rational witness $z$ at each $g=0,.01,\ldots,1$, rounding the square root **up** with an integer square root. For fixed angles the original $F$ is quadratic with second derivative $\lambda(\sin a-1)\in[-\lambda,0]$. It exceeds its linear interpolant by at most $\lambda(.01)^2/8$. The certificate includes that amount, so the continuous bound uses no assumption that the grid contains the optimum. The price was selected by exploration. The rational verification certifies validity, not optimality.

## Checks, failed attempts and what a test could tell us

Run **python3 -B relaylimit.py** and **python3 -B checks/relay_bound.py**, seed 65009. The simulation propagates the full sign, level, meter and register amplitudes through 128 pulses. It verifies all energy shifts, column norms, and the stationary contrast to $10^{-8}$. Matrices $B,K$ above are named J,K in the code. The experiment samples the energy mixture and the spectral mixture of $R$, then conditions the register on the actual sign and measured branches for each subsequent step. These are standard one-excitation quantum probabilities. A classical mode tree with the same linear maps gives the squared branch weights and still requires a rule for feeding back one outcome.

The [search log](relaylimit-search.csv) retains all ten starts for each search. A four-angle control using just the last receipt and current level approached the repeated-angle result. This does not prove its optimality. A first QR parametrization of the internal maps got stuck below the baseline with an unfavorable sign convention. Switching to the polar factor of a real matrix gave candidates near .386658. The internal optimizer flagged precision loss across the recorded starts and found another local value near .09934. The exact small-integer example replaces that numerical evidence for the counterexample only. A first attempt at an upper bound using a squared-coherence penalty also failed to improve the triple estimate on skewed component weights. Pricing the whole group retained the information about the leftover mass.

Use 30,000 independent blocks of 32 arrivals. Include every slot. Keep the [65H](nextsign.md) source, meter and timing checks, invalid scores and .006 aggregate bias allowance. Verify reset between blocks and the restriction on persistent memory energies. Score the mean of 31 signed answers and reject the upper model above $.404+.383/31+.03$. The true upper bound on the mean is .416355 rounded up. The block scores have range length two, giving one-sided sampling risk $e^{-8.64}<.000177$ plus calibration risk. A delayed product measurement with mean .5 secretly counted as immediate has miss risk below $1.7\times10^{-15}$. The [draws](relaylimit-trials.csv) gave .38351 for one direction, .38717 for two and .49810 for the bypass.

This test has insufficient precision to distinguish the small attainable gains. Even with zero bias, using the midpoint between the constant angle and the integer example as a new threshold, the same conservative sampling calculation would require about 11.44 million independent blocks for each one-sided risk below 5%. The registered bias exceeds the difference. No such effect is claimed in data.

The receiver in this calculation is required to make a full energy deposit. Could the same phase statistics occur when an unobserved field carries away the energy?
