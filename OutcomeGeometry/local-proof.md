# 35M · Local blank and clock bounds without permutation symmetry

[Explanation](local.md) · [Originality screen and fixed comparison](local-protocol.md)

## Claim

For any fixed finite collection of coarse outputs, take a sequence of finer partitions into cells $i$. The nonnegative cell readings $X_i$ have a joint law within each experiment. Adding their readings within each output gives the original joint law of coarse totals. There is no other required coupling between experiments. The budgets $\lambda_i\ge0$ sum within each output to a fixed $\Lambda_j$ and in all to $\mu<\infty$. Write $\ell=\max_i\lambda_i$ and let $\ell\to0$. Require at each level

$$
 \sum_i\mathbb E X_i=\mu,\qquad
 p_i=\Pr(X_i>0)\le\lambda_i,\qquad
 v_i=\operatorname{Var} X_i\le\lambda_i . \tag{1}
$$

The total mean could be replaced by a lower bound $\mu$. No other moments of the total, independent placements, identical cells or point process are assumed. Then **the coarse readings are nonnegative integers almost surely and their means are $\Lambda_j$**. If the total is exactly one, each output receives that unit with probability $\Lambda_j$. A mean total of one is insufficient.

### Relation to the action minimum

For a single frequency, $\lambda_i=E_{\mathrm{wave},i}/(a\omega)$, where $a$ is the action calibration. Express $X_i$ in units of $a\omega$. Removing one component costs squared action distance $\lambda_i$. Delaying it by phase $\theta=\omega t$ costs $2\lambda_i(1-\cos\theta)$. Apply the [35L distinguishability argument](curvature-proof.md) to each component with a blank effect that annihilates the matched preparation and with the single-cell delay generator calibrated to the measured variance. This gives (1) if the finite blank bound and the local speed bounds hold. The common denominator $a$ in the distance and energy scales is physical input. A single-component delay can require an external phase reference. Independent intensity measurements alone do not supply a clock.

Alternatively (1) can be checked directly by calorimetry using many independent launches. It is a **static** theorem about arrays. It does not derive the inequalities from energy conservation. The common mean calibration is essential. An always-empty response meets both upper bounds for arbitrary budgets.

## Finite proof

Put $t_i=\mathbb E X_i$. Applying Cauchy–Schwarz to $X_i1_{\{X_i>0\}}$ gives
$$
 t_i^2\le p_i(v_i+t_i^2),\qquad
 t_i\le b_i=\frac{\lambda_i}{\sqrt{1-\lambda_i}}\quad(\ell<1).
$$
Zero budget forces a zero reading. For a group $J$ the total possible upward deviation from its budget is at most $\sum_{i\in J}(b_i-\lambda_i)$. Total mean calibration bounds its downward deviation by the analogous sum outside $J$. In particular, with $\Lambda=\sum_{i\in J}\lambda_i$,

$$
 -(\mu-\Lambda)c\le \mathbb E\sum_{i\in J}X_i-\Lambda\le\Lambda c,\qquad
 c=(1-\ell)^{-1/2}-1 . \tag{2}
$$

For the squared error relative to a unit on each positive cell we have the exact identity

$$
 L=\mathbb E\sum_i(X_i-1_{\{X_i>0\}})^2
 =\sum_i(v_i+p_i+t_i^2-2t_i)
 \le\sum_i t_i^2\le\sum_i\frac{\lambda_i^2}{1-\lambda_i}
 \le \frac{\mu\ell}{1-\ell}. \tag{3}
$$

The distance of a group total from the nearest nonnegative integer is at most its absolute difference from the group's count of positive cells. Bound the sum of the absolute errors by Cauchy–Schwarz over the positive cells and the probability space. Writing $Y_j$ for the coarse readings gives
$$
 \mathbb E\sum_j \operatorname{dist}(Y_j,\mathbb N_0)
 \le\sqrt{(\textstyle\sum_i p_i)L}
 \le\mu\sqrt{\ell/(1-\ell)} . \tag{4}
$$

This proves the claim since the coarse law is fixed. There is no infinite-sequence extension argument or exchange of probability-zero events over uncountably many competing settings. For $\ell=0$ everything is zero. Equation (4) gives an upper bound on the probability that **any** output is at least $\delta$ from a whole unit by dividing the right side by $\delta$. If the vector of actual coarse readings differs in law from grouped readings, add the expected sum of absolute discrepancies under any validated coupling to (4). This controls a physically meaningful change in energy, whereas total variation alone need not control the mean of unbounded readings.

Known error bars can be propagated without assuming a uniform per-cell bias. If $p_i\le u_i<1$, $v_i\le w_i$ and total mean is at least $C$, use $b_i=\sqrt{u_iw_i/(1-u_i)}$, $L\le\sum_i(w_i+u_i+b_i^2)-2C$ and the same Cauchy–Schwarz bound with $\sum_i u_i$. A negative upper bound signals incompatible inputs. A fixed false-positive floor times an increasing number of cells invalidates the ideal limiting argument. If only a probability above some positive energy threshold is known, it cannot replace $p_i$ without a bound on missed smaller readings.

## Sharpness and limits

With mean one and $M\ge4$ equal cells of known equal means, (3) gives $L\le1/M$ and (4) improves to $1/\sqrt M$. Select a single uniform cell and put $1\pm1/\sqrt M$ there with equal probabilities. Each cell has positive probability and variance both $1/M$. The distance of the total to the nearest integer is exactly $1/\sqrt M$, proving optimality of the exponent even with known individual means. With unequal means the single-cell bound can also be attained. On the first half of cells deposit $1/\sqrt{1-1/M}$ conditional on selection, and on the other half deposit twice one minus that amount. These laws meet the total calibration and the first half reaches the upper bound of (2). The [examples](local-bounds.csv) include unequal budgets and a zero cell.

The sharp examples at changing $M$ fail to keep one fixed coarse law. Conversely a smooth deterministic unit spread over every subdivision always preserves its total and passes the variance check but violates the occupancy bound. A threshold of .02 hides all its cells once $M>50$, [destroying observed additivity](local-threshold.csv). A fixed-total model putting a double amount in one uniform cell out of $M$ has budgets $2/M$, passes the occupancy bound and fails the variance bound for $M>2$. Loss or a hidden battery can break mean or clock calibration as in [35L](curvature.md).

## Independence fails

Give the first two marks independent fair leading binary digits $B_1,B_2$ and let $B_3$ be their sum modulo two. Each mark then has an independent uniform address inside its indicated half, with fresh independent remainders for all three. The resulting three positions are pairwise independent uniform draws on $[0,1]$. The three-position law is invariant under permutation of the marks, but the **cell** readings are not invariant under arbitrary rearrangements of equal cells. A fixed hierarchy of physical partitions is consistent by construction.

For a region of length $x$, the total $X$ counts marks, so $\mathbb E X=3x$, $\operatorname{Var}X=3x(1-x)$ and $\Pr(X>0)\le3x$. This proves (1) for **every** grouping of the interval. Even for a bounded real delay pattern $f$ the variance of the sum of the three individual phase generators is $3[\int f^2-(\int f)^2]\le3\int f^2$, just as for independent positions. The full higher-order law is nevertheless different. The right-half count has probabilities $(1/4,0,3/4,0)$ instead of the independent $(1,3,3,1)/8$. Pairwise independence of mark addresses is distinct from agreement of the complete joint law of two meter totals.

For the optical comparator use three photons in one input, vacuum in the rest, common splitter and energy-resolving absorption. The grouped right count is binomial by the creation-operator expansion. The alternative is a classical programmed allocation. It can also be modeled by preparing a different correlated state directly at the outputs. It supplies no alternative prediction for an already specified quantum input and passive coupling.

## Measurement and verification

Independently establish a three-unit source and energy resolution, balanced division, live windows, full absorption and adequate separation between launches. Interleave blanks and independently injected calibration pulses. Include missed, lost, dark, saturated and ambiguous readings in the .02 systematic allowance on the odd probability. Do not select only runs where the observed total happens to be three. If the budget cannot be met, withdraw the error guarantee. With [44 launches](local-test.csv) choose independence above .25 observed odd fraction, the specified parity model otherwise. For either fixed law the directional error is at most $\exp[-2(44)(.25-.02)^2]<.01$. No other region was optimized for a test.

The [solver](local.py) sums ordered address triples on grids of 4 to 64 cells and separately constructs quantum output amplitudes. Every two-address frequency is compared with the uniform pair, then the means and variances for selected regions are checked to $10^{-9}$. [The data](local-data.csv) include 3/8, 5/16, alternating cells and an irregular seven-cell set on 16 cells. The numerical integrations over these finite spaces are exact apart from floating-point rounding. No experimental trials are reported.
