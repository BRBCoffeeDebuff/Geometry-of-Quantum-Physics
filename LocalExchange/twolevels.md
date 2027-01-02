# 77N · Two boundaries for one quarter-turn

[Index](README.md) · [Prior work and test design](twolevels-protocol.md) · [Program](twolevels.py) · [Data](twolevels-data.csv) · [Checks](twolevels-checks.csv) · [Grid](twolevels-grid.csv) · [Mixtures](twolevels-samples.csv) · [Trials](twolevels-trials.csv) · [Replay](README.md#replay)

**A pair of separate quantum sources can go where ordinary waves cannot.** Give each source the same squeezing, meaning a narrower uncertainty in one wave component and a wider uncertainty in the other. Align their narrow axes. Compare an empty exit before and after one input turns through a quarter of a cycle. Keep measuring the two arms separately as a control.

The blue line in the figure is the exact upper limit for a fluctuating classical wave with standard Poisson detection. Separate squeezed sources can get above it. The green curve is an upper bound for any two quantum sources without path entanglement. A pair in a coherent superposition of both left and both right can get above **both**.

![The measured contrasts allow two different comparisons. A fixed classical intensity threshold can also copy all eight raw probabilities, then fail at 45 degrees.](twolevels.png)

**The instrument is essential.** On the right, ordinary waves compared to a fixed intensity threshold match every one of the eight probabilities predicted for a shared photon pair. Those circles and crosses lie on top of one another. An extra angle separates this particular example. This does not establish that an angle scan removes every imitation.

## A sharp classical limit

Use the [77M four-phase difference](pairturn.md#four-readings-of-one-exit) $D_2$ of silence probabilities and switch overlap $C=r_{10}+r_{01}-r_{00}-r_{11}$ with the same calibrations. Then
$$
\begin{array}{lr}
\text{coherent mixtures, Poisson detection}&2|D_2|\le C,\\
\text{separable inputs, quantum threshold measurement}&2|D_2|\le2\sqrt C-C .
\end{array}
$$
The second inequality is [77M](pairturn.md). Here is the first. Condition on the classical fields $a,b$ after matched losses. Put $x=\|a\|^2,y=\|b\|^2,t=(x+y)/2$ and $z=\langle a,b\rangle$, in expected detected photoelectrons. Without dark events, $F(\phi)=e^{-t+\operatorname{Re}(ze^{i\phi})}$, hence
$$
D_2=e^{-t}[\cosh(\operatorname{Re}z)-\cosh(\operatorname{Im}z)].
$$
By $|z|\le\sqrt{xy}$ and the identity $\cosh s-1=2\sinh^2(s/2)$,
$$
|D_2|\le2e^{-t}\sinh^2(\sqrt{xy}/2)
\le2e^{-t}\sinh(x/2)\sinh(y/2)=C/2.
$$
The middle step is Cauchy–Schwarz on the positive odd-power series for $\sinh$, including the factorial weights. The final step uses $C=(1-e^{-x})(1-e^{-y})$. Take mixtures by linearity and the triangle inequality. A common dark probability scales both contrasts in the same way. This also covers a common random conversion gain, conditioned on its value before setting choice.

Equal parallel waves saturate the upper boundary at $C=(1-e^{-x})^2$. Turning one by a quarter-cycle reaches the lower boundary at the same $C$. Mixtures fill the interval. As with the sign test, $C=1$ is a limiting case. Unlike that test, [the separable quantum region](oddprofile.md) now extends strictly beyond the coherent region, as shown next.

## Two ordinary quantum calculations

**Local superpositions.** Put $\sqrt{1-u}|0\rangle+\sqrt u|2\rangle$ in each arm independently. The [number calculation](pairturn-data.csv) gives $C=u^2$ and $D_2=u(1-u)$. This violates the first bound for $0<u<2/3$. For instance $u=.4$ gives $.16,.24$. Neither path is entangled with the other.

**Two independent squeezed vacua.** Let the local mean before loss be $n=\sinh^2 r$ and let $\eta$ be equal efficiency including transmission. In units of vacuum quadrature variance one the incoming covariance after loss is
$$
S=(1-\eta)I+\eta\,\operatorname{diag}(e^{-2r},e^{2r}).
$$
A phase rotation $R$ of one arm leaves the measured exit with covariance $(S+RSR^\mathsf{T})/2$. The [Gaussian vacuum probability](https://arxiv.org/pdf/quant-ph/0403234#page=4) for covariance $M$ is $2/\sqrt{\det(I+M)}$. At equal axes the exit is squeezed like either input. At right angles it is thermal. Thus before dark events
$$
q=[1+n\eta(2-\eta)]^{-1/2},\quad
C=(1-q)^2,\quad D_2=q-(1+\eta n)^{-1}.
$$
At $n=1.25,\eta=.8$ with dark probability .01 this gives $C=.10508$ and $D_2=.17246$. The [single-beam half and full efficiency test](fringeandblank.md#how-much-is-already-known) yields $q(.8)-q(.4)^2=.11864$ before dark counts and finds no violation. The phase comparison uses an additional matched source and a relative reference. Without control of that reference averaging can destroy the signal.

## An exact imitation on eight settings

Use the **same linear optics**, but let a classical meter click exactly when the intensity exceeds .6 in fixed arbitrary units. Choose input intensities $(1.44,.16)$ or the reverse fairly and an independent relative sign. These choices precede the setting. The switch rates are $(0,.5,.5,1)$. The two inputs add as intensities in the switch test. At the monitored mixer output the intensity is $.8\pm.48\cos\phi$. The click rates at the four quarter turns are $(.5,1,.5,1)$. These eight numbers are exactly those of the ideal shared pair. No hidden communication with the meter and no discarded gates are needed.

To also match one chosen symmetric loss setting, use this pulse with probability $\eta^2$. With probability $2\eta(1-\eta)$ send just one randomly chosen arm with intensity 1 or 1.6 fairly. It always triggers when admitted on its own and triggers half the time after an equal split. With the remaining probability send vacuum. Include the same independent dark process. This **retunes the source mixture for the selected efficiency**. It makes no prediction for an unannounced change of loss after emission.

At the unused angle $\pi/4$ the two-survivor component clicks half the time for this classical threshold, compared to three quarters for the ideal photon pair. At $\eta=.8,d=.01$ the total rates are .4852 and .6436. The [raw table](twolevels-data.csv) checks three efficiencies. A completely different failure, 50% excess gain on the mixer route alone, gives a false violation even with Poisson conversion. Calibrate the response curve and match the two routes independently.

## Decision, including a failed precision target

For the [registered comparison](twolevels-protocol.md) choose all eight settings uniformly. Count a success for a click on blank or both, silence on either single, silence on an even phase step and a click on an odd step. The success probability is $.5+(2D_2-C)/8$. All triggers count, with missing values treated as silence. Use the same [window, recovery, isolation and angle checks](fringeandblank.md#a-fixed-test-with-no-fitted-fringe) and independently calibrate squeezing, relative phase, transmission, dark probability, contamination and setting quality. Multiphoton components of the squeezed state belong to the prediction. Only departures from that source count as contamination.

With .004 conditional score error the calibrated classical upper bound is .504. At the specified squeezed alternative, including .01 arbitrary replacement and a dark probability at most .01, the floor is $.99(.52997893\ldots)-.004=.52067914\ldots$. Reject the calibrated Poisson mixture at 10,299 successes out of 20,000. The [exact sampling tail](twolevels-trials.csv) is below .001. Including .001 calibration risk gives less than .002, or less than .006 for the three separate fixed decisions in 77K/L, 77M and 77N by a union bound. The decision concerns the classical comparison only. It cannot certify entanglement.

**The .95 power target was missed.** Conservative power before calibration risk is .94832. Retain the design as registered. For a future independently fixed run of 21,000 gates, the same binomial calculation with cutoff 10,809 gives .95881 power and .000972 sampling risk rounded up. This is a planning estimate. Do not extend a completed test after inspecting its outcomes.

## Independent checks

Run **python3 LocalExchange/twolevels.py** in the [replay environment](README.md#replay), seed 77014. The [number-basis check](twolevels-checks.csv) evolves every even total-number sector by exponentiating the balanced mixer, then weights each occupation by the chance all its photons are missed. Increasing the total cutoff from 4 to 128 puts all nine probabilities within $10^{-8}$ of the covariance calculation. [Strength and loss grid](twolevels-grid.csv) · [Random multimode overlaps and mixtures](twolevels-samples.csv) · [Synthetic and exact tails](twolevels-trials.csv). No measurements were made.

An angle and an overlap give two clean boundaries, one of them sharp. The conversion law makes the inference possible. The geometry of the wave by itself still allows the threshold example.
