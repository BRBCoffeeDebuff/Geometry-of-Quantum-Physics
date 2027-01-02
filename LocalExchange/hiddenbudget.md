# 88Q · What finite calibration can conceal

[Index](README.md) · [Prior work and test design](hiddenbudget-protocol.md) · [Program](hiddenbudget.py) · [Data](hiddenbudget-data.csv) · [Effects](hiddenbudget-settings.csv) · [Controls](hiddenbudget-trials.csv) · [Replay](README.md#replay)

**One percent calibration error does not tell us how much of the hidden comparison a receiver could copy. We also need to know who knows the phase.** At a 70/30 test the smallest possible disagreement is 33.01% if the apparatus knows the phase. Secretly choosing between two opposite phases raises that floor to 40.60%. With perfect endpoint calibration both give [42%](honestcounts.md).

Here calibration means the average error at the two extreme inputs. A receiver optimized for agreement can bias the intermediate count rate. For instance the coherent optimum above returns first answers 72.55% of the time. Imposing extra calibration requirements could raise the floor.

![Least disagreement under a mean calibration cap for coherent and secretly randomized phases](hiddenbudget.png)

## A three-setting experiment

Send a single qubit in state $|0\rangle$, $|1\rangle$ or $\sqrt{1-p}|0\rangle+e^{i\phi}\sqrt p|1\rangle$, $0<p<1$. Choose the setting privately. Each time supply an independent uniform share $x$ to the receiver, even on calibration trials. It has no other clue to the setting. Require one binary answer every time. Use ordinary quantum effects, allowed to depend arbitrarily on $x$. The target on the test input is $1\{x<p\}$. The design can target a fixed test gain in advance. No outcome is discarded.

Let $e$ bound the mean of the probability of answering 1 on the zero input and 0 on the unit input. Allow $0\le e\le1/2$. For a known phase use a fixed change of basis to make the test state real. For a secret phase take equally likely $0,\pi$ without a correlated reference accessible to the receiver. The test density matrix $\rho$ then loses its off-diagonal entries.

Only the averages $E_+$ and $E_-$ of the first-answer effect over $x<p$ and $x\ge p$ matter. These are arbitrary effects, and constant choices on each interval realize every pair. Write $w_+=p,w_-=1-p$, $Z=\mathrm{diag}(1,-1)$ and $\bar E=\sum_s w_s E_s$. The two observable averages are
$$
 C=\frac{1+\operatorname{tr}(Z\bar E)}{2},\qquad
 R=p-\sum_{s=\pm1} w_s s\operatorname{tr}(\rho E_s).
$$
Minimize $R$ subject to $C\le e$. This formulation fixes the frequencies of the two prescribed guesses, a restriction distinct from [general randomness certification](hiddenbudget-protocol.md).

## Private phase gives a piecewise linear floor

Set $m=\min(p,1-p)$, $M=1-m$. The minimum is
$$
 R_{\rm private}=2p(1-p)-M\min(2e,m)-m\min((2e-m)_+,M).
$$
Start with the exact basis measurement. For $x<p$ only changing an answer on the zero basis state from 0 to 1 helps. Each unit of change weighted by interval size buys $1-p$ in risk reduction, with capacity $p$. For $x\ge p$ the useful change on the unit basis state buys $p$ with capacity $1-p$. The common budget is $2e$. Spend it first at the larger return. Both changes are ordinary randomized decisions on the measured input. This proves necessity and attainment. It is also the minimum worst-phase risk if the source can choose the phase against the receiver, since the attaining strategy ignores phase.

## Known phase gives a two by two eigenvalue problem

For $t\ge0$ put $H_s=s\rho-tZ$. Write $\operatorname{tr}(H)_+$ here to mean the sum of the positive eigenvalues of $H$. Then
$$
 R_{\rm coherent}(p,e)=
 \sup_{t\ge0}\left[p+t(1-2e)-\sum_s w_s\operatorname{tr}(H_s)_+\right].
$$
For each $t$ the right side inside the brackets is the minimum over effects of $R+2t(C-e)$, hence a lower bound. Maximization of $\operatorname{tr}(H_sE_s)$ takes the positive eigenspace of $H_s$ and any fraction of its null space. If the resulting cost equals $e$, or $t=0$ and the cost fits, equality follows. These choices exhaust the budgets as follows.

Put $d=1-2p$. The two eigenvalues of $H_s$ are
$$
 \frac{s\pm\sqrt{1+4t^2-4std}}{2}.
$$
At positive $t$ with $t>sd$ take the rank-one positive projector. Its contribution to $C$ before the weight is
$$
 \frac12\left(1+\frac{sd-2t}{\sqrt{(sd-2t)^2+4p(1-p)}}\right).
$$
It decreases continuously in $t$. With $0<t<sd$ the effect is the identity for $s=+1$ or zero for $s=-1$, costing $1/2$. At $t=sd>0$ vary the null-space coefficient between the two choices, filling the gap. As $t\to\infty$ the cost tends to zero, the [sharp endpoint limit](honestcounts.md). At $t=0$ choose each null-space component to minimize calibration cost. This matches the limit from above and gives perfect tracking for $e\ge m/2+mM$. The prescription finds a feasible optimum for every budget.

At balance the rank-one formula simplifies to
$$
 R_{\rm coherent}(1/2,e)=\tfrac12-\sqrt{e(1-e)}.
$$
Take projectors onto $(\sqrt e,\pm\sqrt{1-e})$. Their off-diagonal parts cancel in the mean, while their opposite signs let the test responses separate. The same square root appears in [prior guessing bounds](hiddenbudget-protocol.md). Away from balance the optimal two projectors need not be mirror images. For small $e$, expansion of the displayed costs and eigenvalues gives $R=2p(1-p)-2\sqrt{p(1-p)e}+O_p(e)$. Privately removing coherence reduces this square-root sensitivity to a linear one.

## Checks and a rejection rule

Run **python3 -B LocalExchange/hiddenbudget.py**. A separate linear program optimized mixtures of 4,096 real projector directions and the two constant outputs. Real parts suffice for real input states since conjugate averaging preserves feasibility. Across all cases the discrepancy was below $1.78\times10^{-6}$ for coherent and $10^{-9}$ for private phase. The [effect matrices](hiddenbudget-settings.csv) independently verify the eigenvalue and cost constraints. The initial zero-penalty routine chose an arbitrary null-space component that sometimes cost too much and left the numerical solver without a bracket. Minimizing the cost in that null space resolved it. The [broken controls](hiddenbudget-trials.csv) show how revealing the random phase restores the coherent advantage. Disclosing the test label permits perfect agreement even with zero calibration error.

Use a single preregistered test at $p=.7$ with privately randomized phase. Record all answers, share labels, omissions and multiple events. Use a fixed binary fallback for every invalid record and count it. Randomly interleave 10,000 of each basis input and 20,000 test launches. Under independent stable trials add .00961 to each of the observed mean endpoint error and observed test disagreement for simultaneous one-sided coverage of at least 95% by Hoeffding and a union bound. Increase both allowances for certified systematic errors. Reject the specified model if the upper disagreement is still below the private-phase floor evaluated at the upper calibration error, capped at .5, using the least favorable calibrated gain. Check source purity, inaccessible phase, uncorrelated shares and setting leakage independently. At observed endpoint error .01 and negligible other uncertainty the floor at the confidence limit is .39255. A phase leak achieving .33010 disagreement would be detectable on this scale.

This checks a trusted qubit input, an independent share and a conditional quantum receiver. It is an engineered calibration proposal, with no observed violation. A natural detector need not reveal its hypothetical share. A next question is whether repeating the same unobserved share across independent receivers could expose the mechanism through accessible correlations.
