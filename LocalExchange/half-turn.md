# 61Z · How much can one interference fringe hide?

[Index](README.md) · [Prior work and test design](half-turn-protocol.md) · [Program](half-turn.py) · [Data](half-turn-data.csv) · [Checks](half-turn-tests.csv) · [Probes](half-turn-probes.csv) · [Replay](README.md#replay)

Imagine a small clock with two paths. One path gets a phase proportional to the energy the meter gained. Recombine the paths. If every gain is the same, the clock hand always points the same way. Different gains can blur the hand. **How much spread in energy could make the blur we saw?**

Suppose the meter can gain between zero and four units. Set the phase so those endpoints differ by half a turn. An interference contrast of $1/\sqrt2$ means the standard deviation is **between 1 and $\sqrt2$ units**. Equal chances of 1 and 3 give the smaller spread. Gains of 0 and 4 with probabilities $(1+1/\sqrt2)/2$ and $(1-1/\sqrt2)/2$ give the larger one. The two hands point in different directions but have equal length. Use the direction as well and the two examples are distinguishable.

![Allowed standard deviations at two phase settings. At three quarters of a turn the largest spread can require three energies.](half-turn.png)

This test needs access to the meter itself. Watching only the light come back can give perfect return for both a fixed gain and a fluctuating one. One full turn introduces another failure. The two endpoint gains then point exactly the same way.

## What the instrument measures

Start the meter at a sharp zero. Hold one input preparation fixed and suppose the accepted state has probability $p>0$. The accepting projector commutes with the meter energy. No bound on the number of accepted states or on the rank of the preparation is needed. Write $E$ for the spectral outcome of the final meter energy on acceptance. For the comparison assume known support in a closed interval of width $B>0$ centered at $E_c$. Put $X=E-E_c$. Spectator correlations are allowed.

Use the [standard reference experiment](../OpticalStates/oneclock-proof.md#1-the-controlled-quantity). Start a fresh reference in an equal superposition. Apply the phase $e^{i\theta X}$ on one path only, by the corresponding operator on the meter. Here $\theta$ has units of inverse energy, for example a calibrated delay divided by $\hbar$, with sign chosen by the path convention. The two reference quadratures have conditional expectations given by the real and imaginary parts of
$$
\chi=\mathbb E e^{i\theta X},\qquad v=|\chi| .
$$
This follows by tracing out the meter and residual in the off-diagonal block of the reference. The same complex average follows for ordinary phasors mixed with these weights. The energy distribution is an input in both accounts. Count a signed result of zero for every failed launch and report acceptance alongside the two joint averages. Those averages estimate $p\chi$. A phase applied equally to both paths cancels. Including the residual energy in the controlled phase instead can make the generator constant across all accepted alternatives.

### Why a different reversal test misses the spread

In [61Y](unread.md#what-the-light-can-miss) take perfect transfer and two equally frequent ready labels. For each label the probabilities of the low gain $\Delta$ are $(1\pm z)/2$. The high gain is $3\Delta$. Apply a meter phase, reverse the receiver and test just the incident light. At $u=\theta\Delta$ the return is
$$
q(u)=\cos^2 u+z^2\sin^2 u .
$$
Indeed on each label the amplitude is $\cos u\pm i z\sin u$ up to a common phase. At $z=1$ light returns with certainty for every delay. The controlled reference instead gives $v=|\cos u|$ for every $z$, since the two labels have opposite imaginary terms. At $u=\pi/4$ the contrast is about 0.7071 even when the light returns perfectly. A fixed $2\Delta$ gives 1 in both tests.

For a fixed binary return measurement on the accepted ensemble, changing only its preceding phase from zero to $\theta$ gives the [statistical angle bound](half-turn-protocol.md)
$$
|\arcsin\sqrt{q_\theta}-\arcsin\sqrt{q_{0}}|\le \theta\,\sigma,\qquad \sigma^2=\operatorname{Var}(E).
$$
Here $q$ denotes the conditional return. Purify the ensemble. The overlap modulus of the two purifications is at most $\sqrt{q_\theta q_0}+\sqrt{(1-q_\theta)(1-q_0)}$ by Cauchy–Schwarz on each measurement outcome. The angle of the purifications is at most $\theta\sigma$ as below. This gives a lower limit only, zero in the hidden-label example.

## The exact ambiguity from visibility alone

Take $a=\theta B/2$ with $0<a\le\pi$ and put $b=\arccos v$. Over **all distributions supported in the allowed interval**, the feasible visibilities are $\max(0,\cos a)\le v\le1$. Every variance in the following inclusive interval occurs.
$$
\frac{b^2}{\theta^2}\le \sigma^2\le \frac{B^2}{4}
\begin{cases}
(1-v^2)/\sin^2 a & a<\pi,\quad v\ge-\cos a,\\
(1+v)/(1-\cos a) & \text{otherwise}.
\end{cases}
$$
At the internal transition the upper formulas agree. This claim uses only the contrast. A known spectrum with gaps, a measured mean or the phase of $\chi$ may narrow the range.

**Feasibility and the smallest spread.** The centered real part is at least $\cos a$. Conversely $b\le a$ and equal masses at $\pm b/\theta$ give contrast $v$. For the lower bound, represent the phase change as a curve of unit vectors $f_t=e^{it(X-\mathbb E X)}$ in the square-integrable functions of the distribution. Its speed is $\sigma$. From 0 to $\theta$ its length is at least the ordinary spherical distance using the real inner product, which is at least $\arccos|\langle f_0,f_\theta\rangle|=b$. This is the usual energy–time speed limit. The balanced pair attains it.

**First upper estimate.** For an independent copy $X'$ the difference has magnitude at most $B$. The decreasing function $\sin t/t$ on $[0,\pi]$ gives
$$
1-v^2=2\,\mathbb E\sin^2(\theta(X-X')/2)
\ \ge\ 4\sin^2 a\,\sigma^2/B^2 .
$$
Endpoint masses $w,1-w$ attain equality if $4w(1-w)=(1-v^2)/\sin^2 a$ is feasible. This requires $v\ge|\cos a|$ for $a<\pi$. Beyond half a turn some attainable contrasts fail this test.

**Second upper estimate.** Apply the same sine inequality to the distance from the midpoint. Then
$$
1+v\ge1-\operatorname{Re}\chi
=\mathbb E(1-\cos(\theta X))
\ge(1-\cos a)\,4\mathbb E X^2/B^2
\ge(1-\cos a)\,4\sigma^2/B^2 .
$$
For $v\le-\cos a$ put total probability $(1+v)/(1-\cos a)$ equally on the endpoints and the rest at the midpoint. Its mean is centered and $\chi=-v$. This reaches the second estimate. For example, at $a=3\pi/4$, $B=4$ and zero contrast the first estimate allows variance 8, larger even than the unconstrained maximum 4. The sharp answer is $4/(1+1/\sqrt2)$.

**No gaps between the extremes.** For $v<1$ increase the occupied half span $t$ continuously from $b$ to $a$. Use the first endpoint construction at $\pm t/\theta$ with $a$ replaced by $t$ until $t=\pi-b$, then use the second construction with the midpoint as well, stopping at $a$. The laws join at the balanced endpoint pair and their variances vary continuously. The intermediate value theorem suffices. At $v=1$ and $a<\pi$ the only possibility is zero variance. At $v=1,a=\pi$ arbitrary weights at the endpoints give the full variance range. With no verified support cap one can add whole phase periods to some receipts and obtain arbitrarily large variance with the same contrast.

## Proposed test, errors and checks

Calibrate the reference phase on known energies, the allowed band independently, and the contrast of each arm at fixed gain. Check leakage of the controlled coupling to the residual. Loss imbalance, dephasing and timing error can all mimic a spread. Use two randomly interleaved groups of 10,000 independent launches. For quadrature $j$ measure acceptance frequency $\hat p_j$ and signed joint average $\hat u_j$. Allow absolute systematic errors 0.005 and 0.01 and sampling radii 0.025 and 0.05 respectively. Hoeffding and a union bound give sampling failure at most $8e^{-12.5}<0.000030$ for the single specified comparison. Add calibration failure separately.

Intersect the two intervals $\hat p_j\pm0.03$ with $[0,1]$ to obtain $[p_-,p_+]$. For a consistent nonempty region with $p_->0$ take
$$
v_-=\frac{\|(|\hat u|-0.06)_+\|_2}{p_+},\qquad
v_+=\min\left(1,\frac{\||\hat u|+0.06\|_2}{p_-}\right)
$$
with componentwise absolute values and positive parts. A failed calibration, inconsistent region or vanishing lower acceptance bound is inconclusive. Exclude a single occupied gain for that input only if $v_+<1$. At nominal full success and joint means $(1/\sqrt2,0)$ the visibility interval is about $[0.6471,0.7933]$. At the specified half turn this allows standard deviations from about $0.8335$ to $1.5248$ units. Uncertainty in the phase scale or support requires taking the union over their independent calibration intervals.

[Program](half-turn.py) compares the reduced reference density matrix with a direct trace, the optical inverse with the two-label formula, and the characteristic function with the independent-difference formula. [Checks](half-turn-tests.csv) include 1,800 random laws, continuous uniform quadrature and both extremes at 101 contrasts per phase span. Extreme variance errors were below $2\times10^{-15}$ in squared units at tolerance $10^{-9}$. [Simulated tests](half-turn-probes.csv) use seed 619908 and 20,000 repetitions per case. At full success the rule detected all specified variable cases with correct coupling every time. With $p=1/8$ it detected none. Phasing the conserved total also hid the effect. The fixed control had zero rejections. These are sensitivity checks without added bias, not experimental trials. If testing all twelve rows as separate hypotheses, multiply the single-comparison risk bound by twelve.

**Decision.** One calibrated phase setting and two reference readings suffice to constrain the spread even when the initial apparatus is mixed. The measurement uses a calibrated energy generator. It supplies neither an absolute energy scale nor a reason that nature should choose one particular gain. The prior work screen is limited and no claim of priority is made.
