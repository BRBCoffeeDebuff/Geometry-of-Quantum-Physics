# 84A · What a finer grid of energy readings can prove

[Index](README.md) · [Prior work and test design](finerquiet-protocol.md) · [Program](finerquiet.py) · [Data](finerquiet-data.csv) · [Mesh](finerquiet-mesh.csv) · [Bound](finerquiet-bound.csv) · [Controls](finerquiet-checks.csv) · [Samples](finerquiet-trials.csv) · [Replay](README.md#replay)

**Imagine that one bright spot and sixteen extremely faint ones each get an independent coin toss.** Heads sends the entire spot through. Tails sends it to a monitor. Even if the faint spots together carry only a thousandth of the energy of the bright one, the monitor is exactly empty only once in $2^{17}$ trials on average. If it tolerates a quarter of the main energy, half the trials pass.

This matters when using [four energy readings](randomexits.md) to infer the response of another device. A small error in energy need not be a small error in the number of completely empty records.

![Exact silence falls sharply with the number of traces. Refining cells distinguishes whole amounts, diffuse energy, and a mixture.](finerquiet.png)

Two results survive. With a consistent hierarchy of finer cells, an exactly vanishing **limiting** score forces individual whole contributions. At a finite resolution a small score controls a monitor with a specified tolerance. These conclusions concern an independently randomized switch per cell. A passive optical filter with the same average throughput is a separate comparison.

## The limit of the measured score

Take the space of labels to include path as well as frequency, so two contributions at the same color can separate. Use a finite positive random energy measure $E$ on a compact metric space and continuous frequency $x\in[1,u]$. Use nested finite measurable partitions of decreasing mesh tending to zero. A cell $C$ gives energy $e_C=E(C)$ and frequency label $x_C$ in its frequency range. This presumes consistency of the underlying additive records under subdivision. It does not assume uniform placement, equal energies or independent cells.

Write $H=E(1)$ for total energy and $W=\max(1,H)^{-3}$. At each resolution the independent routing of [83Z](randomexits.md) measures the expectation of
$$
 W G,\qquad G=\sum_C e_C(e_C/x_C-a)^2,\quad a>0.
$$
Here and below energies and frequencies use fixed calibrated reference units. If the atoms of $E$ have masses $b_j$ at points $y_j$ and the remaining diffuse energy is $H_d$, the limiting score is
$$
 \mathbb E\left[W\left(\sum_j b_j(b_j/x(y_j)-a)^2+a^2H_d\right)\right].\tag{1}
$$

**Proof.** On each launch write $G$ as an integral against $E(dy)$ of the squared deviation for the unique cell containing $y$. By continuity from above for finite measures the mass of that cell tends to $E(\{y\})$, and its representative frequency tends to $x(y)$. Use dominated convergence first within the launch, then over launches since $WH(H+a)^2\le(1+a)^2$. This yields (1), including possible singular continuous energy.

Consequently the limit vanishes if and only if almost surely every record consists of finitely many atoms of energies $a x(y_j)$, possibly none. Finiteness follows from the lower bound $a$ and finite $H$. A nonzero multiplicity at a completely inseparable point counts as one atom with the **combined** energy. A single launch can contain arbitrary correlations among the distinct positions. No statistics of their locations follow from this equality.

For a new experiment with the **same** input law, independently pass or reject each cell with probability $p(x_C)$ of passage, continuous and strictly positive. For any fixed finite atomic record all its points are eventually separated. The probability of zero rejected energy therefore tends to
$$
 \prod_j p(x(y_j))=\exp\left(\int\frac{\log p(x(y))}{a x(y)}\,E(dy)\right).
$$
This is precisely the response used in [83X](oneenergymean.md) for this randomized architecture. Conditional on the aggregate spectrum the expression is unchanged, since it only uses that spectrum. One can apply the 83X mean comparisons to these switches, provided the frequency band, integrability, tested masks and retained-energy conditions there also hold. Neither this equality nor the switches establish interference between paths.

## Finite resolution

A smooth distribution inside each of a finite list of observed cells can reproduce all their totals. Even one unit in one cell may later resolve into two halves. Conversely two units in one cell pass a half switch together with probability .5, where the power rule would give .25. Two separated halves give .25 instead of .5. The [controls](finerquiet-checks.csv) keep those errors visible. Consistency through a finite depth cannot justify extrapolation to infinite resolution.

For a single finite record put $x_i=x_C$, $e_i=e_C$, take $p_i\in[e^{-L},1]$ and define
$$
 Q_*=\prod_i p_i^{e_i/(a x_i)},\qquad
 Q_\delta=\Pr(\text{rejected energy}\le\delta\mid(e_i)),\quad 0<\delta<a/2 .
$$
For $D=\mathbb E WG$ and $A=\mathbb E WH$, the following bound requires no infinite resolution assumption,
$$
 \mathbb E W|Q_\delta-Q_*|
 \le \left(\frac4{a^2\delta}+\frac{4L}{a^3}\right)D
       +\frac{2L}{a^2}\sqrt{A D} .\tag{2}
$$

Call cells with $e_i/x_i<a/2$ small. Their total energy $S$ is at most $4G/a^2$. Each other cell has energy at least $a/2$. If $S\le\delta$, the tolerance test passes exactly when every other cell passes. Otherwise charge at most $S/\delta$ in probability error. In the log of $Q_*$, dropping small cells costs at most $LS/a$. On the rest, replacing the exponent by one costs at most
$$
 \frac{L}{a}\sum_{\rm rest}|e_i/x_i-a|
 \le\frac{L}{a}\sqrt{G\sum_{\rm rest}1/e_i}
 \le\frac{2L}{a^2}\sqrt{GH}.
$$
The exponential is 1-Lipschitz on negative real arguments. Multiply by $W$, average and apply Cauchy–Schwarz to obtain (2). The launch weight is important. For a uniform bound $H\le H_{\max}$ one can remove it at the cost of multiplying by $\max(1,H_{\max})^3$. Without such control the weighted result can understate failures on bright launches.

For $p_i=e^{-s x_i}$ the reference is just $Q_*=\exp(-sH/a)$, accessible with one total energy meter. The left side of (2) dominates the absolute mean of $W(1_{\rm pass}-Q_*)$ in that experiment. At $a=1$, $x=1$, half transmission and $\delta=.25$, an upper score bound .001 and $A\le1$ would give a weighted error bound below .063. The [83Z](randomexits.md) primary design's conservative uncertainty by itself is far too large to claim this precision. The right side can exceed one and give no useful information.

**Why exact silence fails.** At one color with $a=x=1$, take one unit plus $n$ cells each carrying $\epsilon/n$ and $p_i=1/2$. The weighted gap is $\epsilon(1-\epsilon/n)^2/(1+\epsilon)^3$, the exact success rate $2^{-n-1}$, and the power prediction $2^{-1-\epsilon}$. For arbitrarily small positive $\epsilon$ the last two can differ by nearly one half. Small error in the cubic score gives no uniform absolute-error guarantee for exact silence.

## A two-threshold check

Use a calibrated main energy 1 and 16 auxiliary cells with aggregate energy either zero or .001 equally spread. Switch independently at half transmission and read total rejected energy on **all** triggers. Count events in $(.00001,.25]$. The ideal probabilities are 0 and $.5(1-2^{-16})$. With 200 independent launches classify the high-rate alternative above .25. Allow an absolute window-probability bias of .02. The two one-sided Hoeffding error bounds are each below $10^{-8}$, conditional on that budget. Verify the switch rates and isolation independently, and bound window misclassification with meter blanks and known energy injections near zero and the first nonzero trace at .0000625. The lower threshold is demanding. A null constrains this specified trace pattern only. It does not establish an ideal vacuum detector.

Run **python3 -B LocalExchange/finerquiet.py**, seed 8401 and the [recorded environment](README.md#replay). The first 200 simulated trace launches gave .505 in the window. Exact route enumeration matches the binomial sums through eight traces within $10^{-10}$. Four thousand randomly selected arrays satisfy the finite bound. The [mesh series](finerquiet-mesh.csv) uses two colors with uniform diffuse energy and atoms, independently checking the direct sum against its algebraic expansion. Grid points are deterministic. The simulated trace control is an engineered energy input, with no assertion that such fractional optical excitations exist.

**Assessment.** Randomizing whole cells gives one concrete route from an analog equality to a quiet response. The equality remains an experimental premise. Matching average throughputs does not entitle us to replace the switches by coherent optics. The comparison with actual interference is the next issue.
