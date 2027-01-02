# 75W · What three temperatures can tell us

[Index](README.md) · [Prior work and test design](blanktherm-protocol.md) · [Program](blanktherm.py) · [Data](blanktherm-data.csv) · [Hidden states](blanktherm-tail.csv) · [Trials](blanktherm-trials.csv) · [Replay](README.md#replay)

A detector can keep a mark while a second part of the apparatus takes an unknown amount of the energy. To learn what the detector itself got, try to undo the write from three different preparations. Cool only the detector. On separate trials check how often each preparation is already in its ready state. That last check removes a change in the overall scale of the counts.

**If the corrected rate drops by the same factor twice, the size of the drop tells us the deposit.** For that conclusion every relevant state of the other part must be represented in the reverse preparation. Even a tiny representation works with exact data. In the simulation at the right, half the real deposits differ by a quarter of an energy unit. One of the corresponding partner states is so rare on the way back that the experiment easily misses the difference.

![A mixture fits two temperature settings. Poor preparation of one partner state hides half of the forward writes.](blanktherm.png)

For example, at inverse temperatures 0, 2 and 4 the corrected rates for a deposit of 1/2 are .5000, .18394 and .06767. A mixture of 1/4 and 3/4 with suitable weights gives the **same first two** rates and .08494 at the third. Exact equality of the two successive ratios matters. Describing a noisy graph as straight will not do.

## Why three settings work

Let the full input be a known pure state $I$ with the local store $D$ in a particular ready eigenstate of its bare energy. Subtract that eigenvalue to define $Q$, in energy units. Define the time of readout, switch off the interaction or specify the bare measurement, and fix a successful external tag. In that sector the forward state is the unnormalized vector $V=PU|I\rangle$ on $D$ and all remaining modes $L$, with $p=\|V\|^2>0$. The tag does not resolve or modify $Q$. An energy law here is the spectral law in this state, conditional on the tag. The forward frequency of the tag and all failures must also be counted.

Prepare the tag on fresh reverse runs, with $D$ in $\gamma_j=e^{-(b+jh)Q}/Z_j$ and $L$ independently in the same arbitrary state $\tau$. Take $h>0$, $b\ge0$, $j=0,1,2$, finite partition sums, and inverse temperature in inverse energy units. Zero inverse temperature requires finite dimension. Apply the calibrated adjoint and count returns to **all** of $I$, with probability $R_j$. Separately prepare the same $\gamma_j$ and measure the probability $B_j$ of the particular ready state, resolving any degeneracy. Ordinary quantum mechanics gives

$$
B_j=1/Z_j,\qquad A_j=R_j/B_j=\langle V|e^{-(b+jh)Q}\otimes\tau|V\rangle .
$$

For commuting preparations this is the ordinary sum over weighted populations. For a coherent partner the matrix element includes its coherences. No total energy constraint or ladder was used. The resulting positive probability measure $\nu$ weights each local spectral sector by $e^{-bQ}\tau$ in the above expression, divided by $A_0>0$. It has the same null sets as the forward law $\mu$ if $\tau$ is faithful on the occupied partner support. Indeed, the norm of each spectral projection of $V$ vanishes exactly when its image under $e^{-bQ/2}\otimes\sqrt{\tau}$ does. Faithfulness suffices even without a uniform lower bound.

With $X=e^{-hQ}$,

$$
\alpha=A_1/A_0=\mathbb E_\nu X,\quad
C=A_0A_2/A_1^2,\qquad C-1=\operatorname{Var}_\nu X/\alpha^2.
$$

Thus $C=1$ exactly when the deposit on every occupied sector is $q_*=-\log\alpha/h=\log(A_0/A_2)/(2h)$. At $C>1$ use the **first** expression as a reference point only. At $b=0$ and with uniform $\tau$, $\nu=\mu$. A calibrated carrier of angular frequency $\omega$ would assign action $q_*/\omega$. Temperature calibration supplies a physical energy scale. This does not explain a common unit of action.

## How badly can the reverse preparation mislead us?

For $a>0$, outside $|Q-q_*|<a$ we have $|X/\alpha-1|\ge1-e^{-ha}$. Hence the thermal fraction outside is at most

$$
u=\min\{1,(C-1)/(1-e^{-ha})^2\}.
$$

If $0\le Q\le W$ and $mI\le\tau\le MI$ on the relevant support with $m>0$, the weights lie between $m e^{-bW}$ and $M$. The forward odds of the event are at most $\kappa=e^{bW}M/m$ times its thermal odds. The forward fraction is at most $\kappa u/(1+(\kappa-1)u)$. For finite data use simultaneous upper bounds on $C,\kappa$ and enlarge the interval by uncertainty in $q_*$. The exact equivalence above alone gives no useful uniform finite precision.

For a counterexample put half the writes at $(Q,L)=(1/2,0)$ and half at $(3/4,1)$, with orthogonal partner states. Give the latter probability $r$ in the reverse preparation. At $r=0$ the **absolute** rates at every temperature equal those for a certain 1/2 write with a uniformly mixed partner. At $r=10^{-8}$ the exact curvature excess is about $1.55\times10^{-9}$ at $b=0,h=2$. The uncorrected .10-tolerance bound is below $5\times10^{-8}$, the corrected bound is .825 and the true forward fraction is .5. For the two-setting example above the weight on 1/4 is $(e^{-1}-e^{-1.5})/(e^{-.5}-e^{-1.5})$. Drift in the measured blank probabilities alone can also imitate a single amount.

## Prospective test and independent checks

Use six independent batches of 524,288 launches, keeping the denominator even for missing records. Calibrate loss, adjoint, tag, readiness, temperature, product preparation and drift independently. Demand at most .005 absolute systematic error in each log rate after cancellation of common factors. A model of loss must justify that budget at the smallest rates. At family risk .001 use exact one-sided binomial limits with tail .001/6 per rate. Form a lower limit on $R_0R_2 B_1^2/(B_0B_2 R_1^2)$ by lowering the numerator factors and raising the denominator factors. Reject constancy under the stated apparatus assumptions above $e^{.04}$, since the absolute log coefficients sum to eight. Zero rates can make a bound uninformative.

Separately, if a single amount is independently assumed, bound the endpoint log ratio $\log(R_0 B_2/(B_0 R_2))$ with eight binomial tails of .001/8, widen by .02 each way and divide by $2h$. This is a separate estimation family. Split risk if both are primary. Nonrejection alone does not justify that assumption.

The program exponentiates a nine-state generator in both directions, uses full density matrices and compares with the spectral sum to better than $10^{-8}$. It includes complex partner states and the positive triple .6, 2.6, 4.6. In 20,000 synthetic experiments per case (seed 75023), the balanced 1/4, 3/4 mixture was detected 20,000 times, or 19,880 with adverse systematic error. The almost absent partner, the unfaithful case and the wrong blank each gave **zero** rejections. The fixed case with adverse error gave zero too. Median endpoint limits in that case were .483 and .517. The coherent split also went undetected at this precision. Only the registered constancy comparison has the stated risk. These are operating characteristics of an engineered test, with no evidence against conventional physics.

The next question is whether we can compare a fresh reference directly with the written store, dispensing with reverse access to the partner.
