# 87X · Recovering the shares from angles

[Index](README.md) · [Prior work and test design](solveangles-protocol.md) · [Program](solveangles.py) · [Data](solveangles-data.csv) · [Trials](solveangles-trials.csv) · [Trajectories](solveangles-history.csv) · [Replay](README.md#replay)

**Start with the wrong shares. Simulate their angles. Correct the frequencies, then shift them together until the shares add to one. Repeat.** Within the [proved interval](readangles.md) this procedure converges from every feasible starting point. The solver never gets the true shares, their ordering, the central power or an absolute phase.

For one of the two launches with **identical** power readings the angles relative to port 3 were (.264997, −.025551) radians. The reconstruction gave (.200000, .352633, .447367). Interchanging the two angles interchanged the first two recovered shares. All three initial guesses reached the stopping test in eight evaluations.

![Convergence from different starts and the importance of phase calibration](solveangles.png)

## Algorithm

Take the positive normalized gains, duration $0<T\le4$ and measured reference-angle vector $b^*$ with last coordinate zero. Use the principal angles of [87W](readangles.md). Put $d_i=1/2$ initially, corresponding to $X=p$, or start with any normalized shares. Use the prescribed linear wave calculation to predict the angle vector $b(d)$. Update

$$
 v=d+\frac{2}{T}(b(d)-b^*),\qquad
 d_i^{\rm new}=\max(0,v_i+\lambda),\qquad
 \sum_i\frac{p_i d_i^{\rm new}}{1-d_i^{\rm new}}=1.
$$

Bisect for $\lambda$ between $-\max v_i$ and $\min_i[1/(1+p_i)-v_i]$. The first gives zero total. At the other end one share is already one. The total is continuous and strictly increasing once positive. The normalization $P(v)$ is unique. It ignores a common phase shift translated to frequency units and allows exact boundary shares.

## Why this converges

On feasible detunings $\rho(d,d')=\operatorname{osc}(d-d')$ is a complete metric. Differences have both signs unless the vectors coincide, so the metric is between the maximum norm and twice that norm on this compact domain. The normalization satisfies

$$
 \rho(P(v),P(w))\le\operatorname{osc}(v-w).
$$

Indeed, subtract the two shifted vectors before clipping. If their clipped difference has both signs, its largest positive and most negative entries can only decrease in magnitude relative to the extrema before clipping. Common translations do not affect the range. An identical clipped vector gives distance zero.

For fixed data $b^*$, subtract two trial updates before normalizing. By [87W](readangles.md), up to a common constant, each coordinate is

$$
 (1-2a_i)(d_i-d'_i)+2e_i/T,
 \qquad |1-2a_i|\le .41,\qquad
 |e_i|\le .029 T\|d-d'\|_\infty .
$$

The absolute value is at most $.468\|d-d'\|_\infty$, hence the range is at most $.936\rho(d,d')$. Thus the update is a strict contraction even for inconsistent fixed data. With exact observations the true input is a fixed point and is unique. A step of size $s$ bounds the current distance to the fixed point by $s/(1-.936)$ in exact arithmetic. This uses the standard geometric tail estimate, not the empirical convergence rate.

## Measurement errors and false confidence

A fixed point can fit a corrupted angle list or have residual error at a clipped boundary. Check the **forward** residual. For any candidate $d$ and errors bounded by $\epsilon$ on each reference phase, every compatible true frequency list lies within range distance

$$
 R=\frac{\operatorname{osc}(b(d)-b^*)+2\epsilon}{.23 T}
$$

by 87W. Add numerical residual error if present. If the gap from the smallest to next smallest candidate frequency exceeds $R$, the winner is certified. A simpler direct certificate for the label alone is a gap exceeding $2\epsilon$ between the two largest measured reference angles. The inversion explains how much was in each hidden share. It is unnecessary just to order them.

With an independent preparation monitor and simultaneous .001 radian bounds, reject a tested input when its predicted reference list misses an angle beyond the combined phase, input and forward-solver budgets. One complete list for each of the two primary inputs suffices to separate their .29055 radian difference. Guard the principal cut, record low visibility and count unresolved cases. Estimated confidence intervals require simultaneous coverage across all angles. The solver uses ideal real coordinates. Weak illumination can invalidate an assumed angular budget.

## Independent checks

* A separate adaptive propagator produced the observations. The inverse uses RK4 with 96 steps per duration unit and checks the residual at 192. Reference angles changed by less than $2\times10^{-10}$ radians on refinement inside the window. The largest normalization error was below $6.6\times10^{-12}$. The contraction proof applies to the mathematical forward map. Numerical checks are not interval certificates.
* All 68 noiseless inputs inside the window, tried from three starts each, reached a step below $10^{-10}$ in at most nine evaluations with maximum share error below $7.7\times10^{-10}$. With bounded phase noise the median maximum share error was .000652 and the largest .00813. Each certificate resolved the same 54 correct winners among 68 cases. There were eight ties and six unresolved strict comparisons. Counting all abstentions as failures gives 14/68 on this deliberately mixed test set. No population error rate is inferred.
* A missed −.65 radian offset gave median maximum error .547. At $T=8$ a wrapped angle led to a share error .99 despite stopping after two evaluations. The certificate flags in these broken controls are what an incautious application would return. Their assumptions fail.

Run **python3 -B LocalExchange/solveangles.py**, [propagators](phaseorder.py), seed 8724. The independent starts test an algorithm on the same inputs. They are not independent measurements. The method inverts ordinary coherent wave propagation. The next question is what one actual quantum from the two launches could tell us.
