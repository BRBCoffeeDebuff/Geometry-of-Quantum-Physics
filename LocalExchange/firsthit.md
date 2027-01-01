# 82Q · How the first click changes the meter

[Index](README.md) · [Prior work and test design](firsthit-protocol.md) · [Program](firsthit.py) · [Data](firsthit-data.csv) · [Stages](firsthit-stages.csv) · [Checks](firsthit-checks.csv) · [Adaptive grid](firsthit-grid.csv) · [Patterns](firsthit-patterns.csv) · [Trials](firsthit-trials.csv) · [Replay](README.md#replay)

Use some of a pulse to try cancelling one of the three possible phases. If a detector fires, the tested phase is ruled out in the ideal model. Change the reference and use the remaining pulse to tell apart the surviving two. If it stays quiet, keep testing the same phase.

This [known receiver](firsthit-protocol.md) turns out to be optimal for the three-overlap score among strategies that exactly cancel one hypothesis at each step. There are two refinements. **Spend less light at the start, and remember which phase you tested.** Randomizing the order and keeping that choice gives the best worst-pair score too. Randomizing and forgetting it can make all three inputs look identical.

At mean signal photon number one, four portions carrying 19.70%, 22.57%, 26.33% and 31.39% of the energy give average overlap **0.30610**. Equal portions give 0.30720. The best [fixed passive receiver](passivephase.md) gives 0.36788. Smaller overlap means easier discrimination.

![How much the first click helps at one mean photon, and the optimal division of pulse energy into eight slices at three intensities](firsthit.png)

## Precisely which controls are allowed

Use the three coherent phases of [82P](passivephase.md). At each history a policy chooses an amount $d$ of remaining mean signal photon number and applies the ideal displacement that cancels one of the three candidates in that slice. Detect the output. Constrain the total to $\mu$ on every path, with at most $n$ stages. Zero slices allow early stopping. Wasting light cannot help since an extra record can be ignored. This model assumes a coherent phase reference, lossless splitting and control, independent ideal counting and enough time to switch. It does not charge the reference power needed for an ideal displacement. The fixed-receiver lower bound of 82P independent of reference energy still applies to static choices.

The cancelled candidate has count zero. The other two have the same Poisson mean $3d$. At a fixed history the exact positive count therefore supplies no extra likelihood ratio beyond the click. Random choices are allowed and retained. Any further erasure only increases the overlaps.

Write $r=e^{-3\mu/2}$. The minimum mean pair affinity and, with recorded randomization, minimum worst pair affinity are
$$
 F_n=\frac{4r-r^2}{3}+\frac r3
 \min_{1=y_0\ge y_1\ge\ldots\ge y_n=r}
 \sum_{j=1}^n\frac{(y_{j-1}-y_j)^2}{y_j}.
$$
The energy used through step $j$ on the quiet path is $-2\log(y_j)/3$. This is a programmed schedule. It makes no prediction for a hidden transit time.

## Why the quiet path fixes the price

At a given history let $p_i$ be its probability for input $i$, and $B_{ij}=\sqrt{p_i p_j}$. The sum of these three weights, summed over terminal histories and divided by three, is the objective. Suppose the controller cancels candidate 0 and uses slice $d$. Write $x=e^{-3d/2}$. On summing the child weights, the pairs involving 0 acquire factor $x$ because only the quiet outcome is shared. Pair 12 keeps all its weight because its count laws coincide. Thus if the incoming sum is $W$, the outgoing sum is
$$
 x W+(1-x)B_{12}.
$$
Multiplying each weight by $e^{-3u/2}$ where $u$ is the signal energy still available at that node makes the first term telescope. A node contributes the extra cost $(1-x)e^{-3(u-d)/2} B_{12}$ when 0 is cancelled, with the analogous expression for other choices. These costs are nonnegative even on a tree with differing slice sizes on every path.

Follow just the all-quiet history. At step $j$ every input has probability at least $y_{j-1}^2$ of the quiet prefix. No input has accumulated more than $3$ times the energy already spent as its Poisson mean. Therefore the protected pair weight is at least $y_{j-1}^2$. Writing $\Delta_j=y_{j-1}-y_j$, its extra cost before the division by three is at least
$$
 (1-y_j/y_{j-1})(r/y_j)y_{j-1}^2
 =r(\Delta_j+\Delta_j^2/y_j).
$$
Add these terms to $3r$, using $\sum\Delta_j=1-r$. This proves the lower bound for each deterministic tree. Conditioning on an independent random seed and retaining it proves the same for randomized policies.

**Attainment.** Always cancel 0 until the first click. Both untested labels have quiet-prefix probability exactly $y_{j-1}^2$. After a click, cancel 1. The protected pair then includes the impossible label 0, so it contributes zero extra cost on every remaining branch. The three pair overlaps are $r,3F_n-2r,r$ in cyclic order. A uniform recorded cyclic shift of the labels makes each of them $F_n$. Dropping the order instead averages the three laws before calculating overlap. All input laws of the bare click string then coincide.

## Schedule and limit

Each penalty $(a-b)^2/b$ is convex for $b>0$. For $\mu>0$ the optimum has positive slices because splitting a nonzero drop strictly lowers its penalty. Put $u_j=y_{j-1}/y_j$. Differentiation at an interior point yields
$$
 2u_{j+1}=1+u_j^2,\qquad \prod_{j=1}^n u_j=1/r .
$$
Starting above one gives a strictly increasing sequence, and the product increases continuously from one to infinity with the starting value. This gives a unique optimum by convexity. The individual slice is $(2/3)\log u_j$. Vacuum gives zero allocated energy and overlap one.

For fixed finite $\mu$,
$$
 F_\infty=\frac{4r-r^2}{3},\qquad
 n(F_n-F_\infty)\longrightarrow\frac{4r}{3}(1-\sqrt r)^2 .
$$
Indeed each penalty is $(\sqrt{y_{j-1}}-\sqrt{y_j})^2(1+\sqrt{y_{j-1}/y_j})^2$. Bound the second factor below by four and apply Cauchy–Schwarz. Equally spaced square roots give the matching leading term since $r>0$. At positive $\mu$, $F_\infty< e^{-\mu}$ follows from $4t-t^4<3$ for $0<t=e^{-\mu/2}<1$. The limit does not describe a device with fixed dark probability per stage or nonzero minimum switching time.

At $\mu=0.25$ the four-stage value is 0.765952, the fine-slice limit 0.758930, the fixed optimum 0.778801 and the [unrestricted optimum](sharedtriple.md) 0.711961. Exact cancellation with feedback still leaves a gap at this input.

## A switch test

Use the four slices above, prepare label 1 in advance and set the controller to cancel 0 then 1. Keep testing 1 once switched. For each slice assume efficiency 0.90 and a dark mean of 0.001 independent of all others. At true cancellation the count mean is 0.001. Otherwise it is $0.001+2.7d$. Read every launch and flag at least two firing stages. The [sixteen histories](firsthit-patterns.csv) give 0.001936 for a working switch and 0.670694 for a controller stuck at 0. There is no selection on first-click events.

Reject the working calibration above 0.336315, or at least 8 flagged pulses out of 22 independent trials. With absolute rate uncertainty 0.005 in each prediction the one-sided Hoeffding bound is below 1% in either direction. Exact binomial risks and 30,000 repeated trials are in the [table](firsthit-trials.csv). Check the reference, timing, detector recovery between slices and independent dark rates. A late or mistuned pulse can mimic a switching failure. Report missing gates separately and include worst-case changes in the uncertainty budget. The test distinguishes two controller implementations only. Classical intensities with independent Poisson sampling and coherent photon detection give identical probabilities.

## Independent calculations

Run `python3 LocalExchange/firsthit.py` in the [recorded environment](README.md#replay). Seed 82017 controls trial sampling. All binary records through 12 stages are explicitly propagated from complex amplitudes. The complete score agrees within $10^{-9}$. Direct unconstrained numerical minimization in softmax coordinates through eight stages checks the partition independently. The [adaptive grid search](firsthit-grid.csv) uses backward induction over every choice of target and allowed integer slice size after either observation. It stores histories by their surviving labels' accumulated uncancelled energies up to permutation. No value formula or prescribed switch order enters it. A coarse grid leaves visible excess because it cannot split at arbitrary fractions. At 96 energy units the two-stage case at mean two still exceeded the continuous optimum by 0.0000186, so the two-stage grid was refined to 512 units. All nine finest checks then have excess below $0.000005$. The [stage table](firsthit-data.csv) tests convergence through 512 stages separately.

The argument uses the identity of the two surviving count laws when a third phase is cancelled. A receiver allowed to stop short of cancellation need not obey that identity. The next test is whether the restricted optimum survives even a single different first setting.
