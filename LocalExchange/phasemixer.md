# 67Q · One mixer and 31 phase patterns

[Index](README.md) · [Prior work and test design](phasemixer-protocol.md) · [Program](phasemixer.py) · [Data](phasemixer-data.csv) · [Checks](phasemixer-check.csv) · [Trials](phasemixer-trials.csv) · [Optics](phasemixer-optics.csv) · [Replay](README.md#replay)

**Keep the mixer fixed. Turn only the phases of the incoming waves.** For 31 receivers, a list of 31 phase patterns can preserve the [half-absorption comparison](brightest.md). But an easy calibration fails completely. Shine into one input at a time and all outputs receive equal intensities, even if the phase control is stuck. With all inputs active, a wave aimed at the frozen mixer can concentrate everything at one receiver.

![One family of phase errors and a failed single-input check for a frozen mixer](phasemixer.png)

## What to measure

Keep the late independent choice, isolated receivers, half-unit capacity, absolute heat error at most .02 and complete audit $U$ of 67P. The score over $M$ launches is
$$
 D=\left(\sum_t [\min(1,\max_i y_{it}-.02)-.5]_+-.210\,U\right)/M .
$$
Use a physical Fourier mixer $F_{jx}=\exp(2\pi ijx/d)/\sqrt d$ and a mask $D_a$ multiplying input $x$ by $\exp(2\pi i a x^2/d)$. Choose $a=0,\ldots,30$ uniformly at $d=31$. There is no bypass setting. These [established quadratic bases](phasemixer-protocol.md) have a wave ceiling of .206070 before allowing for imperfections. Only relative phases matter. A common quarter-turn applied to all entries changes no output energy.

The setting changes before the waves enter the mixer, after the fields are committed. A modulator that adds energy or mixes frequencies requires a separate check of optical passivity, output frequencies and any available work. A change of labels in software does not implement this experiment.

## A tolerance based on pairs of settings

Allow actual lossless matrices $B_a$ and put
$$
 e_{ab}=\max_{j,k}|(B_aB_b^\dagger)_{jk}|^2-1/d,\qquad
 \bar e=\frac1{\binom m2}\sum_{a<b} e_{ab}.
$$
Here $m=31$ and the maximum is taken **before** the average. Check a simultaneous upper confidence bound $\bar e\le.001$. Each $e_{ab}$ is nonnegative because a row's squared entries add to one. A large unknown common unitary on the input cancels completely. Output phases and row permutations within each setting also leave this calibration invariant.

**Proof.** For the maximizing projector in each basis put $Q_a=P_a-I/d$ and $g=1-1/d$. The [67P proof](brightest.md) used orthogonality. Now $\operatorname{tr}(Q_a Q_b)\le e_{ab}$ for $a\ne b$. Thus
$$
 \left\|\frac1m\sum_a Q_a\right\|_{\rm HS}^2
 \le\frac g m+(1-1/m)\bar e,\qquad
 \lambda_{\rm actual}\le\frac1d+\sqrt{g\,[g/m+(1-1/m)\bar e]} .
$$
At .001 this is .208744 rounded up, below .210. This remains valid if orthogonal unresolved sectors have different bases, provided each sector has the same bound and output intensities add. The maximum of their sum is at most the sum of their maxima. Arbitrary coupling of the sectors is outside this guarantee.

For $B_a=FD_a$ with actual diagonal phase entries $z_{ax}$ the transition intensity is
$$
 |(B_aB_b^\dagger)_{jk}|^2=
 \left|d^{-1}\sum_x z_{ax}\overline{z_{bx}}
 e^{2\pi i (j-k)x/d}\right|^2 .
$$
Only $d$ entries per pair are distinct up to shifts. One way to test them is to send an independently verified inverse image of one output under $b$ into setting $a$. Equivalently measure the Fourier powers of the actual difference pattern. Generating a nominal difference command on a misbehaving modulator does not certify the difference of its actual patterns. Verify the mixer and inverse illumination independently. For general unknown unitary settings, test all relevant row pairs.

## Costs and controls

[Matrix products and discrete transforms](phasemixer-optics.csv) agree within $10^{-9}$. A common phase offset on each input passes, even when large. A common rotation passes even as it changes the single-input calibration substantially. One duplicate mask raises $\bar e$ to .002081, so the registered rule declines to certify it. The [phase scan](phasemixer-data.csv) scales one particular pattern of errors. At .007 radians the average excess is .000551 even though one pair exceeds .001. At .03 radians it is .002388. These are examples, without a universal tolerance in radians.

* **Frozen control.** All 31 settings secretly use $F$. Every separate input still illuminates each receiver at $1/31$. A coherent equal-amplitude input now focuses entirely in one port. With true withdrawal one and a permitted +.02 error the apparent excess is **.29**. The pair test instead gives $\bar e=30/31$ and a wave ceiling of one. An unresolved polarization unaffected by all masks would create exactly this problem even if the tested polarization worked.
* **Only one physically occupied arm.** If other inputs really are empty, the fixed Fourier mixer alone already gives a ceiling $1/31$. Randomization buys protection against unknown simultaneous inputs. It would be wasteful under the stronger preparation assumption.
* **Calibration cost.** With exact Fourier geometry there are 465 pairs and 14,415 distinct entries to bound. For example, under independent categorical trials with no sampling bias, add .00025 to every observed transition frequency when taking maxima. A simultaneous one-sided error probability .001 by Hoeffding and a union bound requires $\lceil\log(14415/.001)/(2\cdot.00025^2)\rceil$ trials per pair, over **61 billion** total. This crude sufficient procedure is expensive. Calibrated continuous power measurements would need an independently supported error budget instead. Neither approach covers drift between calibration and the run automatically.

## Ordinary comparison

Keep [67P's photon occupation and heat model](brightest-protocol.md). At 50% absorption the conservative excess is at least $.998(.50)(.46)-.210=.01954$. Allow .003 additional adverse change and reject above .010 after 65,536 launches. The same centered bounded-variable proof gives [conditional risks](phasemixer-check.csv) below $7.0\,10^{-12}$ for false rejection and .00133 for a miss. The mean floor reaches .013 at 48.58% absorption. Losing even 1.5 percentage points **in total** from the assumed 50% exhausts the conservative mean margin. Include switch losses and any missed output channels. The .001 calibration failure probability in the example would add separately to the false rejection bound.

For a same-mode pair the chance of landing together, conditional on both being absorbed, is the setting average of $\sum_i q_i^2$ for the output probabilities $q$. Recompute this for the actual settings because the complete-set identity need no longer hold. Independent uniform heat errors give a mean excess of about .02988. [Four simulations](phasemixer-trials.csv), seed 67017, give .02878 on a coordinate input, .03179 on a complex input and .02951 on the perturbed mixer. Even the frozen mixer gives .03056 for the photon simulation. **A positive score cannot validate the mixer.**

**Decision.** One mixer is sufficient in this model and absolute phase calibration is unnecessary. The many relative checks may cost more than the actual experiment. Can independent random quarter-turns of the individual arms replace testing a large table of phase patterns?
