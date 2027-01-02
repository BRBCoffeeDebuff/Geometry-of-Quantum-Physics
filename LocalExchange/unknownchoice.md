# 87Z · One photon from an unknown launch

[Index](README.md) · [Prior work and test design](unknownchoice-protocol.md) · [Program](unknownchoice.py) · [Data](unknownchoice-data.csv) · [Checks](unknownchoice-controls.csv) · [Trials](unknownchoice-trials.csv) · [Receiver](unknownchoice-modes.csv) · [Effects](unknownchoice-effects.csv) · [Replay](README.md#replay)

**Imagine that one branch has a slightly different wave from all the others.** Mix the wave common to every branch with the center, then use one combination as a reference for those differences. On all five trained examples this ordinary change of mode basis implements an optimal decision for the symmetrized training ensemble. One photon still gives just one answer.

For three equally weighted branches, duration 4 and an unknown uniform draw, the held-out mean chance of guessing the hidden minimum was **52.38%** with the designed receiver, **33.02%** by direct counting and **33.49%** after erasing the phases and optimizing the remaining decision on training data. Chance is 33.33%. These are simulations. A fresh draw is used every time.

![Held-out performance on new preparations, with dashed lines for chance](unknownchoice.png)

## Exactly what is measured

Use [87Y's one-photon implementation](onecopy.md) with $m$ equal gains and a random share vector. One photon starts at the center. Each trial secretly programs the frequencies from those shares. At the turn the receiver gets only the $m+1$ modes of that photon, with known offsets removed. The task is to name the smallest share. Calibration and test draws must be disjoint. The receiver does not learn the share vector. Sending the assigned frequencies to it separately would trivialize the task.

Direct counting guesses the clicked leaf or guesses uniformly on a center click. After full phase erasure the best rule can instead guess a different leaf if training shows the clicked leaf is less likely. For coherent readout the following reduction gives the exact optimum given the conditional moments. The moments themselves are estimated numerically.

## Symmetry turns the decision into a scalar maximization

Write $l$ for the unit uniform leaf direction and $H$ for the two-dimensional span of the center and $l$. Write $P$ for projection onto the zero-sum leaf space, $r_i=P|i\rangle/\sqrt{(m-1)/m}$ and $R_i=r_i r_i^\dagger$. Condition on winner $i$. The other leaves can be permuted without altering the law. Write the conditional one-photon density matrix as

$$
 \rho_i=A+b r_i^\dagger+r_i b^\dagger+cR_i+d(P-R_i),
$$

where $A$ acts on $H$, $b\in H$, and $c,d$ are real. These coefficients do not depend on $i$. To see the form, average the other leaf indices. Their cross terms with fixed coordinates are constant vectors. Their internal block has constant diagonal and constant off-diagonal entries. Hence the subspace of contrasts among those other leaves is scalar and uncoupled. It vanishes for $m=2$, where we set $d=0$. For example $b$ is the mean of the projection onto $H$ times the conjugate amplitude along $r_i$.

Average any measurement over all simultaneous permutations of leaf and answer labels. This preserves success because the joint problem is symmetric. This [standard reduction](unknownchoice-protocol.md) gives effects of the same block form. Since $\sum r_i=0$ and $\sum R_i=mP/(m-1)$, the identity resolution forces

$$
 E_i=I_H/m+v r_i^\dagger+r_i v^\dagger+eR_i+f(P-R_i),
 \qquad e+(m-2)f=L=(m-1)/m .
$$

Positivity is exactly $e,f\ge0$ and $\|v\|\le\sqrt{e/m}$ by the Schur complement. Choose $v$ along $b$ with the maximum norm for $g=\|b\|>0$. The success optimum is

$$
 \max_{0\le e\le L}\left[
 \frac{\operatorname{tr} A}{m}+2g\sqrt{e/m}+ce+d(L-e)
 \right].
$$

For two leaves use $e=L$. Otherwise use $L$ if $c\ge d$, and $\min(L,g^2/[m(d-c)^2])$ if $c<d$. This follows by differentiation, including the zero-coupling limit by continuity. The expression covers the continuous distribution exactly when supplied its exact moments. Only **one** scalar setting remains once the direction of the two-component vector $b$ is known.

## A receiver one can actually build

In all five training sets $e=L$. For $h=b/g$ take the $m$ unit modes $h/\sqrt m+P|i\rangle$ and the remaining mode in $H$ orthogonal to $h$. The first $m$ are orthonormal because the zero-sum projections have Gram matrix $I-\mathbf1\mathbf1^t/m$. A click in one names that leaf. On the remaining output guess uniformly. This realizes the stated effects. The [receiver matrices](unknownchoice-modes.csv) list amplitudes row by row with the spare mode at output zero. Compare with the [full effects](unknownchoice-effects.csv). A training result at the endpoint does not establish the same endpoint for every ensemble.

For every empirical mixture, the program also forms $Y=\sum_i \rho_i E_i/m$ and takes its Hermitian part. Correct any numerical negativity in $Y-\rho_i/m$ by a common scalar shift of the identity. Then $\operatorname{tr}Y$ upper bounds success of **any** measurement by summing the positive inequalities against its effects. The gap, normalization, positivity and independent scalar search checks were below $10^{-8}$. In the no-coupling and perfect-transfer controls success is $1/m$ and 1. On a state uniformly confined to the losing-leaf contrast space it is $(m-1)/(m(m-2))$ for $m>2$. That control needs $e=0$ and defeats a fixed endpoint rule.

## Numerical and statistical uncertainty

Run **python3 -B LocalExchange/unknownchoice.py** using the [87V solver](phaseorder.py), seed 8726. Fold each of 4,096 independent training draws into the winner-1 frame by symmetry and average over loser permutations analytically. Use the resulting moments to freeze the receiver. Evaluate on 8,192 new, unpermuted draws in each case. A first development run stopped because the refinement subset retained the full gain array. Both arrays now use the same subset. The amplitude change on refinement was below $1.7\times10^{-8}$ and separate adaptive checks differed by less than $1.2\times10^{-9}$.

For the primary setting, training optimum .52428, held-out conditional mean .52382 and sampled photon accuracy .52319 are different numbers. The conditional mean is a lower-variance numerical estimate for that frozen receiver. Its 95% simultaneous Hoeffding radius across five settings is .01799 or less. A separate bound on the **population optimum** uses the empirical symmetrized density matrix. Each sample has Frobenius norm at most 1. The mean norm error is at most $1/\sqrt n$ by independent centering, and changing one draw costs at most $\sqrt2/n$ since two density matrices have nonnegative trace overlap. Bounded differences gives radius $(1+\sqrt{\log(5/.05)})/\sqrt n$. A symmetric effect has trace $(m+1)/m$ and eigenvalues in $[0,1]$, so multiply by $\sqrt{(m+1)/m}$ for the optimum. This second simultaneous 95% radius is .05677 or less at three leaves. These are separate confidence families. Neither incorporates physical miscalibration. The much smaller duration-1 improvement is not established by the conservative validation interval alone.

## Small experiment and limits

Precommit the primary receiver and compare it with direct counts on independent randomized launches drawn from the same law. With a pure single photon and uniform .72 transmission, no dark events, well-separated gates and full detector recovery, no click occurs with probability .28, exactly one with probability .72 and coincidences have probability zero. A missing result receives a uniform independent guess. The predicted primary coherent accuracy becomes .47048 and direct accuracy .33109. For a 10 ns coincidence gate at 1 µs intervals, test recovery, time tags, input isolation, number statistics, accidental counts and actual efficiency as in [87Y](onecopy.md). Measurable contamination requires a calibrated pattern model, not dropping those trials. A single photon in a mode superposition obeys the Born rule at the receiver. The phase model has no independent law for those clicks.

For 2,000 independent preassigned gates per arm, under the ideal loss-only design reject equality in favor of coherent improvement if the difference exceeds $\sqrt{\log(20)/2000}=.03871$ rounded up, by one-sided Hoeffding. For a certified possible differential bias add that bias to the threshold. A null result constrains that receiver and its calibration. Neither a positive difference nor a null result isolates fundamental geometry. Lab timing, prior leakage and every missed gate must be audited unconditionally.

The geometric simplification comes from separating the common leaf wave from the differences. The measurement still uses a learned direction. Next test whether a preparation-independent reference fixed by the pulse alone can account for the leading improvement.
