# 76J · Two identical histograms can hide a reflection

[Index](README.md) · [Prior work and test design](samebins-protocol.md) · [Program](samebins.py) · [Data](samebins-data.csv) · [Overlap matrix](samebins-matrix.csv) · [Tags](samebins-tags.csv) · [Controls](samebins-controls.csv) · [Trials](samebins-trials.csv) · [Replay](README.md#replay)

Two instruments give low, middle and high readings equally often. How differently could they be acting on the wave?

Imagine we can put a label on the wave **before** amplifying it. Take two paths. On the first, apply one instrument's coherent labelling operation. On the second, use the other operation, with the very same label states. Recombine the paths. With identical operations one exit is dark. For two instruments with the same three equal probabilities, the fraction in that exit can be anything from zero to **two thirds**.

![The histograms agree exactly. A separate, reliable reference tightens the limit on disagreement.](samebins.png)

There is a useful distinction here. If each path just attaches a predetermined label, with the rest of the wave unchanged, the labels coincide or they are orthogonal. The exit gets zero or half the signal. Beating half excludes this particular account. Ordinary coherent wave mechanics explains two thirds. An uncontrolled phase between the paths can produce a false positive even with identical labels. If the energy and clock projectors commute, they already have a positive joint table and cannot exceed half. The example uses incompatible tests.

The [previous test](missinghalf.md) needed a specific splitter and a calibrated sum of frequencies. Here a companion reading can be any tag obtained before choosing a test. If the tag predicts both answers exactly and they agree, the two labelling operations must agree on the prepared wave. A poorly predictive tag may tell us very little. The test assumes access to the coherent operations themselves. Reading two ordinary calorimeters does not implement it.

## Exact interval from two sets of counts

For a fixed tag and a common preparation $\rho$, take two projective measurements $P_i,Q_i$ on the same system, with $d$ corresponding bins. Include empty and missed outcomes. In a clock comparison pair each frequency bin with an energy bin using an independently chosen action and predetermined bin edges. This need not have a sharp total, additive particles or a model of the source. Use random choices independent of the source, and no unobserved change of instrument with that choice beyond the specified operations.

Purify to $\psi$ and suppress identities on the purifying system. Write $u_i=P_i\psi,\ v_i=Q_i\psi$. The coherent markings are the isometries $\sum_i |i\rangle P_i$ and $\sum_i |i\rangle Q_i$ into a shared register and unchanged system space. These fix phases as well as probabilities. The two unconditional histograms at this tag are $p_i=\|u_i\|^2$, $q_i=\|v_i\|^2$. A balanced recombination with the minus output monitored gives

$$
 h=\tfrac14\sum_i\|u_i-v_i\|^2
 =\tfrac12\left(1-\operatorname{Re}\sum_i\langle u_i,v_i\rangle\right).
$$

One can instead apply common independent random signs to the label bins in each path, using controlled phase operations $\sum_i s_iP_i,\sum_i s_iQ_i$. Averaging the minus intensity leaves this same $h$ since cross terms have zero mean. A single all-positive sign pattern would always give zero.

Put $C_p=\operatorname{diag}(p)-pp^T$ and similarly $C_q$. With $s$ the sum of singular values of $\sqrt{C_p}\sqrt{C_q}$, the entire attainable interval is

$$
 \boxed{\frac{1-p\cdot q-s}{2}\ \le h\le\ \frac{1-p\cdot q+s}{2}.}
$$

The sign of the cross term matters. Identical statistics permit $0\le h\le 1-\sum_i p_i^2$. A deterministic label leaves no freedom. Two disjoint supports force $h=1/2$.

**Proof.** Orthogonality within each labelling gives $\sum_i u_i=\sum_i v_i=\psi$ and $\langle\psi,u_i\rangle=p_i$. Center the columns by subtracting $p_i\psi$ and $q_i\psi$. Their Gram matrices are exactly $C_p,C_q$. Factor the centered columns as isometries on the supports of the two square roots. Their relative map is a contraction. The real trace of the cross product is therefore at most $s$ in absolute value by singular value decomposition. The original overlap adds $p\cdot q$. This is the [known matrix alignment calculation](samebins-protocol.md).

For attainability put both centered sets in a space perpendicular to $\psi$. Rotate one set into singular vector alignment to attain $+s$ or into opposite alignment to attain $-s$. A common phase of that centered set interpolates continuously. Add the original means back. Each set is now orthogonal with the prescribed squared lengths and sum $\psi$, since both centered Gram matrices kill the all-ones vector. Project onto the individual nonzero vectors, placing any orthogonal complement in an arbitrary bin. These are genuine projective tests with the required action on $\psi$. The construction can use $d$ dimensions since both centered ranks are at most $d-1$. Empty bins are allowed.

With multiple tags, average the endpoints using the observed tag weights. Every conditional bound must hold. Without a dimension or source restriction the joint extrema are attainable by using orthogonal subspaces for the tags and a single block diagonal pair of measurements. If we know the tag states overlap or the available system is smaller, this argument only supplies outer bounds.

**Exact agreement.** $h=0$ means $P_i\sqrt\rho=Q_i\sqrt\rho$ for every $i$. It establishes projector agreement on the support of the preparation. For $\rho\ge\lambda I$ on a known probe space of interest (meaning $\rho\ge\lambda\Pi$ with its projection $\Pi$), $\sum_i\|(P_i-Q_i)\Pi\|_{\rm HS}^2\le4h/\lambda$. A fourth, unused direction can give conflicting answers while $h=0$ on the entire probed subspace. Agreement at one binning gives no resolution within a bin.

## Worked example

Let $\psi=(1,1,1)/\sqrt3$, let $P$ read the three coordinates and set $Q_i=U P_i U^\dagger$ for $U=2|\psi\rangle\langle\psi|-I$. The second set is reflected about the prepared ray. Since $U\psi=\psi$, both give the same probabilities. The [matrix of overlaps](samebins-matrix.csv) has diagonal $-1/9$ and off-diagonal $2/9$. It is a Kirkwood–Dirac table, which need not be a positive joint distribution. The diagonal sums to $-1/3$, giving $h=2/3$. This is the direct conventional derivation. For classical predetermined labels the overlap matrix is nonnegative with total one and $h\le1/2$.

If a three-valued tag makes each correct bin probability .9 and the others .05 each, the largest allowed $h$ drops to $1-.9^2-2(.05)^2=.185$, though discarding the tag still allows $2/3$ for equally weighted tags. The [curve](samebins-tags.csv) varies this reliability. No measured sign or clock variable was deleted from an unsuccessful trial.

## Calibration and attempt to disprove

Run **python3 samebins.py** here with seed 76010. For 100 cases at 2, 3, 4 and 7 bins, the program builds bases with prescribed first rows, applies the projectors and the final coupler, and compares to the covariance formula within $10^{-9}$. It scans 125 independent complex orientations per case. Classical extrema from a transport linear program fall inside the interval. The three-bin reflection is checked without optimizing. All eight binary phase masks together reproduce the direct intensity. [Phase controls](samebins-controls.csv) include a permutation and a relative sign reversal. That reversal alone changes $h=0$ to $h=1$.

* **Primary comparison.** Fix the equal three-bin reflection example. Use 600 independent normalized trials. A minus exit counts one, everything else counts zero. Include failed launches, loss and dark events in the independently verified allowance of .02 on the probability, relative to the ideal coherent comparison. Reject the phase-free common-label model at 351 or more. The exact tail at .52 is .000803 and power even at $2/3-.02$ is .99924. If the allowance is statistical, add its failure probability, budgeting at most .00019 for total size below .001. The [20,000 simulated campaigns](samebins-trials.csv) gave 13 rejections at .52 and 19,984 at the least favorable alternative. This is a single primary rule. The other settings are controls.
* **Checking the quantum interval itself.** On independent calibration trials for each tag, estimate both histograms. With $m$ probabilities being estimated simultaneously, put each in its sampled interval with half-width $\sqrt{\log(2m/\alpha)/(2n)}$ for its own sample size $n$ under independent trials. Include tag weights if unknown. Intersect with the probability simplices and take the outermost possible endpoints over that set, enlarging for systematic errors. A simple conservative substitute follows by projecting the sum and difference of the columns onto $\psi$, giving $\|p-q\|^2/4\le h\le1-\|p+q\|^2/4$. Test a fresh port proportion against the enlarged interval with its own confidence bound. Add the risks for calibration and validation and any multiple primary claims. Such a failure challenges the shared preparation, projective markings or coherent implementation jointly. Screening a set of energy scales requires simultaneous coverage across that set.

**Assessment.** The angle between two possible labellings is a measurable geometric quantity at the coherent stage. Matching probabilities leaves this angle open. The extra cost is phase control and matched ancillary states. This proves no selection of one outcome, absolute energy unit or spacetime shortcut. Does maximum disagreement force the particular reflection in this example, even when no histogram has been supplied?
