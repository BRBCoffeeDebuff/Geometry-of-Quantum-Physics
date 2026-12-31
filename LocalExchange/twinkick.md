# 69N · A dark port that compares two copies

[Index](README.md) · [Prior work and test design](twinkick-protocol.md) · [Program](twinkick.py) · [Data](twinkick-data.csv) · [Checks](twinkick-checks.csv) · [Controls](twinkick-controls.csv) · [Filters](twinkick-filters.csv) · [Trials](twinkick-trials.csv) · [Replay](README.md#replay)

**Compare two copies directly.** Split a control wave, let the left arm turn the phase of the first copy and the right arm turn the phase of the second, then recombine. If every copy carries the same amount the two turns agree and one port stays dark. Fluctuations send some signal there. Changing both charges by the same amount makes no difference.

The catch is how the turns are chosen. Take a source with readings 0 and 16 in proportions 80:20. With 16 equally spaced strengths $0,1/16,\dots,15/16$ both readings give exactly the same phase at every setting. Pick uniformly from the continuous interval [0,1] instead. The dark port now fires on **16%** of trials. A finite number of independent continuously chosen trials can test a specified spread without assuming a maximum charge.

![Discrete choices miss large separations at multiples of 16. Giving both copies the same draw can suppress the signal completely](twinkick.png)

## How to read the result

Use identical charges with law $\mu$ on two independent preparations of the same low frequency. Choose a fresh strength t independently after preparation, uniformly from 0 to $1/w$ in cycles per unit charge. Width w has charge units. A selective kick applies $e^{2\pi itQ}$ on one system, with the same t in both alternatives. Calibrate an equal splitter, the zero of the interferometer and which charge couples. This requires **more access to the low systems** than [69M](boundarykicks.md). It removes the high note, the sign preparation, the rank estimate and the assumed charge band.

Let r be the mean dark probability. Then some interval of width w contains at least

$$
1-\frac{r}{b},\qquad b=\tfrac12\left(1-\frac{1}{2\pi}\right)=0.42042\ldots
$$

of the individual charge law. For instance a true dark rate of 1% guarantees at least 97.62% in one interval. No location is inferred. Zero error with continuous choices forces a point mass. A finite error is compatible with arbitrarily large variance.

**Proof.** In each joint sector with charges X and Y, the two paths reach the dark port with amplitude difference $(e^{2\pi itX}-e^{2\pi itY})/2$. At fixed t this gives mean dark rate $(1-|\phi(t)|^2)/2$, where $\phi(t)=\mathbb E e^{2\pi itX}$, using independence. This is ordinary interferometry. The same formula holds with classical random phases. On averaging t,

$$
r=\tfrac12\mathbb E\!\left[1-\frac{\sin z}{z}\right],\qquad z=2\pi(X-Y)/w
$$

with the ratio one at zero. For $|X-Y|>w/2$, $|z|>\pi$. The sine ratio is nonpositive up to $2\pi$ and at most $1/(2\pi)$ thereafter. Hence $r\ge b\,\Pr(|X-Y|>w/2)$. Given Y, the chance of landing within $w/2$ of it cannot exceed the largest width-w interval mass. This proves the bound. The same argument with r zero uses $\sin z/z<1$ for every nonzero z. The [classical tail argument and random filters](twinkick-protocol.md) are established tools.

**If only the high system is accessible**, test D specified centers $c_j$ instead. Use fresh independent strengths for D successive binary filters. Subtract a reference phase $2\pi it_j c_j$ at each step. Since all the filters are functions of Q, conditional on charge x the probability of every port being dark is the product of the D individual probabilities. For x outside every width-w window each averaged factor is at least b. Thus the missed mass is at most the all-dark probability divided by $b^D$. This consumes calibrated centers and becomes insensitive at large D. [Two-window check](twinkick-filters.csv). No outcomes need to be discarded. A missing outcome can conservatively count toward the all-dark rate.

## Exactly which assumption prevents folding?

For any fixed list of real settings $t_j$, there are arbitrarily large separations L for which all $Lt_j$ are arbitrarily close to integers. To see this in m settings, partition the unit cube into $K^m$ equal boxes and place the fractional parts of $n(t_1,\ldots,t_m)$ for $0\le n\le K^m$. Two share a box. Their positive index difference L gives errors at most $1/K$. As K grows either L is unbounded or a repeated L is an exact period, with arbitrarily large multiples. Thus even an irrational finite menu has no uniform positive error floor against all separated binary laws. Truncating a countable menu to a finite set of probability near one gives the same obstruction. This is [ordinary phase recurrence](twinkick-protocol.md).

The model needs a calibrated **physical distribution** of strengths. Recording only rounded values is fine if the actual kicks have the continuous distribution. A digital menu of exact rotations fails. More generally if the cosine transform of the strength distribution is at most $1-2b'$ outside $[-w/2,w/2]$, use $b'$ instead of b. A total variation calibration error $\epsilon$ can change the averaged dark probability by at most $\epsilon$. Exact discrete settings and a continuous law are at total variation distance one.

[Controls](twinkick-controls.csv) expose two more failures. If X and Y are always the same fluctuating draw then r vanishes. If the strengths differ by a fixed amount, even a constant charge can yield a bright signal. A common offset in charge cancels for matched strengths, while an offset of 1,000 units with a strength mismatch of 1/2,000 cycles per unit reverses the fringe. A coupling to a compensating partner instead of the intended charge remains invisible. These effects require physical calibration, including the absence of shared variables between the sources.

## Precision and decision

The single [registered test](twinkick-protocol.md) rejects a low law with no width-w interval above .8 if at most 13 of 400 independent fresh pairs fail. Count dark results and all missing results as failures. The null predicts at least .08408 before bias. Allowing .005 absolute bias, the lower-tail risk is .0000951 or smaller. At .005 true error plus adverse bias the upper-tail miss risk is .0000679. Keep the loss, imbalance and phase-control budget within the applicable error allowance. [Binomial tails and 50,000 simulated batches per case](twinkick-trials.csv). These are design calculations only.

[Direct controlled evolution](twinkick-data.csv) agrees with integration by adaptive quadrature, and [1,000 random tests](twinkick-checks.csv) check the characteristic function and offset symmetry. Seed 69014, numerical tolerance $10^{-9}$ and five sampling standard errors. The deterministic grid columns explore folding. Their points are not trials.

**Decision.** Prefer this simpler diagnostic where matched selective control and independent sources are justified. It measures the repeatability of a chosen charge at one frequency. It cannot identify energy, determine an action scale or explain how a detector chooses an outcome. A different question is whether physical conservation across directions can force repeatability without any new phase control.
