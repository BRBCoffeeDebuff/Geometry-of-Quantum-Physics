# 86N · How much must two counters share?

[Index](README.md) · [Prior work and test design](fewthresholds-protocol.md) · [Program](fewthresholds.py) · [Data](fewthresholds-data.csv) · [Grid search](fewthresholds-trials.csv) · [Random gates](fewthresholds-samples.csv) · [Replay](README.md#replay)

Imagine two detectors with copies of a clock. They first check which quarter of a turn the shared hand is in. They then each draw a fresh, private position in that quarter. The left detector prefers low positions, the right high positions. A split near the middle of a quarter sometimes makes **both** fire. If the detectors can miss a quarter of the incoming signals, a gap between their acceptance regions can hide every such mistake.

![Four shared labels leave a sequence of coincidence peaks. Loss shrinks them and eventually removes them.](fewthresholds.png)

At 95% efficiency and four shared labels, the **least possible average coincidence probability is 2.2456%** across uniform splits. Some split must reach at least 4%. At 75% the same devices can match all four one-photon records perfectly. Requiring an exactly shared hand position would change the resource count. A continuous hand can carry infinitely many different instructions.

## What the counters see

Fix the incident wave, mode, phase at the receivers, gate and available detector state distribution. Randomize the power split $p,1-p$ independently of that state. No communication or additional shared noise. Each end has its local power and a common label $j$ of probability $w_j>0$, with $\sum w_j=1$ and at most $K$ labels. Private random inputs are conditionally independent. The response at fixed label is nondecreasing in local power. Require unconditional marginals $A=\eta p,\ B=\eta(1-p)$, $0<\eta\le 1$. Set $h=1-\eta$.

For double rate $C$, the records in order neither, A alone, B alone, both have probabilities

$$
(h+C,\ A-C,\ B-C,\ C).
$$

A single photon in one input of a lossless splitter, vacuum in the other, with matched efficiency and no dark reports gives $C=0$ by the single-excitation state $\sqrt p\,|10\rangle+e^{i\phi}\sqrt{1-p}\,|01\rangle$. Independent threshold counters calibrated to those marginals give $C=AB$. Ordinary coherent light with independent Poisson detections instead gives $A=1-e^{-\mu\eta p}$ and the corresponding $B$ and $C=AB$, where $\mu$ is incident mean photon number. Keep the actual marginals when comparing these instruments.

## Conditional theorem

For uniform splits and even for one monotone receiver, with exact marginals,

$$
\int_0^1 C(p)\,dp\ \ge\ \sum_j\frac{(w_j-h)_+^3}{6\eta w_j}
\ \ge\ \frac{(1-Kh)_+^3}{6\eta K},\qquad
\sup_p C(p)\ \ge\ \max_j\frac{(w_j-h)_+^2}{4w_j}
\ \ge\ \frac{(1-Kh)_+^2}{4K}.
$$

Here $x_+=\max(0,x)$. Both first bounds are attained simultaneously for every weight list. Uniform weights attain both last bounds. At $\eta=0$ everything vanishes. A zero-double solution for every split exists precisely when every weight is at most $h$, equivalently $\eta\le 1-1/K$ when weights are free.

**Proof.** Write $X_j=w_j a_j(p)$ and $Y_j=w_j b_j(1-p)$ for the marginal masses assigned to label $j$. Independence gives $C_j=X_jY_j/w_j$ and $C=\sum C_j$. Since $X_k+Y_k\le w_k+C_k$, summing over all labels except $j$ gives

$$
w_j-h-X_j\le Y_j+C-C_j.
$$

Multiplying by $X_j/w_j\in[0,1]$ and using positivity gives the single-label bound
$C\ge f_j(X_j)=X_j(w_j-h-X_j)_+/w_j$. Only A needs monotonicity. Its nonnegative increments sum to $\eta\,dp$, so each $X_j$ is Lipschitz and runs from zero to at least $w_j-h$ by the terminal marginal. Thus it passes the peak of $f_j$ if positive. For the average, sum **after** weighting each inequality by $dX_j$,

$$
\eta\int C\,dp=\sum_j\int C\,dX_j\ge\sum_j\int_0^{X_j(1)} f_j(x)\,dx
=\sum_j\frac{(w_j-h)_+^3}{6w_j}.
$$

The function $(w-h)_+^3/w$ extends convexly to zero, with second derivative $2[1-(h/w)^3]$ above $h$. Use Jensen and pad with zero weights if necessary. The peak function increases with weight above $h$ and some weight is at least $1/K$.

**Attainment.** Partition $[0,1]$ into consecutive bins $[l_j,l_j+w_j]$. Choose a common bin according to its weight. Independently sample $u,v$ uniformly in it. A reports if $u<\eta p$, B if $v>\eta p+h$. The two unconditional positions are uniform. A double is possible only in the bin containing **both** cuts. In this bin $X_j=\eta p-l_j$ and $Y_j=w_j-h-X_j$. As $p$ varies the positive pieces are disjoint parabolas with precisely the areas and peaks above. Boundaries carry zero conditional probability. This is also a construction for unequal weights. At $K=1$ it returns $\eta^2/6$ and $\eta^2/4$.

## Checks and limits

* Run **python3 -B fewthresholds.py** in a disposable copy of this directory using the [pinned environment](README.md#replay). [Integration](fewthresholds-data.csv) uses adaptive quadrature split at the knots and separate midpoint checks, tolerance $10^{-8}$. [Direct gates](fewthresholds-samples.csv) use seed 8614, 200,000 gates per case and all four records. The 12 cases pass a joint 99% Hoeffding check with radius $\sqrt{\log(96/0.01)/400000}$. At 95% with four labels the observed double frequency is 0.02228 in simulation.
* [Independent optimization](fewthresholds-trials.csv) uses settings $i/s$ and integer capacities $mw_j$, with $\eta=s/m$. Restrict both responses to be monotone. Rising A increments have total $1/m$ per step. Allocate unused capacity to dummy slots. Do the same for B in reverse order. Each feasible allocation is a transportation polytope with integral margins in these units. Splitting capacities into identical slots reduces to doubly stochastic matrices. A bilinear minimum can take a vertex on each side by optimizing one side at a time. Enumerate A assignments, solve B by minimum-cost matching. In all 16 cases ordered bins attain the grid optimum. This finite observation alone proves no continuum result.
* For piecewise linear interpolation of the two masses the exact integral exceeds the grid trapezoid by $\sum_{i,j}\Delta X_j(-\Delta Y_j)/(6sw_j)$, at most $K/(6ms)$ since each rise is at most $1/m$ and each total fall is at most $w_j$. Both endpoint coincidences vanish. Seven equal labels at eight equally spaced settings can give **zero** despite the ideal continuum floor $1/42$.
* With arbitrary nonmonotone responses, weights $1,2,4$ divided by seven encode the binary digits of $7p$ on that grid. Let B take the complement. Three labels suffice there. [45L](../OpticalStates/onecut-proof.md) explores the infinite code. A shared continuous uniform draw also gives exact exclusion even with monotonicity by using the same position twice. Independent private draws within a finite common bin are the crucial restriction.

**Measurement.** Keep each triggered gate, including blanks. Count both reports within one predeclared window. With independent uniform splits, certified exact linear marginals at 95% and at most four common labels, 50,000 independent gates and a rejection threshold below 0.012 give a one-sided false rejection probability at most $\exp[-100000(0.022456-0.012)^2]<0.00002$. A one-photon benchmark with at most 0.001 multiphoton gates and at most 0.0001 dark probability per arm has doubles at most 0.0012 by a union bound. Exclude carryover with separated gates and monitor timing, leakage and accidental loss. The ideal calibration of an entire curve is the weakness. A finite list of observed margins needs its own test.

**Decision.** The coupling to a common hand costs a discrete resource under these assumptions. The calculation says nothing about whether there is a shared hand, whether it has finite precision, or why a click should carry one unit of action. The quantum prediction takes a shorter route once the one-photon premise is supplied.
