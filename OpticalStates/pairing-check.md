# 37B · A finite reference test, with a deliberately broken control

[Picture](pairing.md) · [Proof](pairing-proof.md) · [Predictions fixed before computing](pairing-protocol.md) · [Solver](pairing.py) · [Plot](pairing_plot.py)

## One physical comparison

Prepare two empty modes and an independent empty spare. Use a drive in calibrated passive bases with amplitude gains 2 and 1.4 and reciprocal sine gains. Apply its reverse, mix the first mode and spare through a real rotation of angle $\pi/4$ with positive first row, then apply the forward drive. Measure silence on their normalized sum. The other ports are ignored without conditioning. Count every launch, flag missed gates and bound their effect separately. Compare with bypassing both active operations. The ideal common power transmission after the network is .5.

Use reference tones to determine the two gains and the sign of the sum, then calibrate the relative phases, mixer ratios, recovery, gate width, detector dark rate and attenuation independently of this run. Stray modes and imperfect reversal can dominate a small-angle signal. The power calculation below needs independent trials and at most .003 absolute systematic error on each predicted probability, including failures to record. It does not establish that precision in a laboratory.

For either real component, let $x=2$ or $1/2$ and $c=\cos t,s=\sin t$. Adding the two final rows of the sandwich gives the variance in vacuum units

$$
v_x=\tfrac12[(c-s/x)^2+(c+xs)^2].
$$

The ideal quantum prediction is $2/\sqrt{\prod_x(1.5+.5v_x)}$. It agrees with propagating the measured scans and separately evolving a full Gaussian quantum covariance before loss. [Three methods](pairing-data.csv) give .88880317 for the active circuit and 1 for bypass. A noiseless ordinary-wave label model also gives 1 on blank, independent of the linear gains. The comparison can separate these mean laws. Conventional and reconstructed quantum predictions coincide.

[Decision table](pairing-test.csv). For one blinded choice, below .94440158 select the active implementation, above select bypass, at equality report inconclusive. With gap $d=.11119683$ the one-sided Hoeffding design uses $\lceil\log(100)/[2(d/2-.003)^2]\rceil=833$ launches for risk at most .01 per direction, excluding calibration runs. A failure tests those implementation predictions. It cannot establish a perfect inverse, exact zero slope or a theorem about nature. Only this comparison is primary.

## Adversarial tests

The deliberately broken map is $M=S\oplus rI\oplus I/r$, with $S=\mathrm{diag}(2,1/2)$ and $r=1.5$. Assign it the blank change $B=a(SS^T-I)\oplus0\oplus0$ in the [proof's units](pairing-proof.md#a-distribution-identity). For any tested word the inverse is given by (1). The one-pass matrix $K$ is antilinear. The conjugating parts of $M$ and $M^{-T}$ are opposite, so the two-pass linear term in Eq. 3 vanishes for every intervening passive network. The complex-linear parts differ on the idle arms. With swaps of modes one and two, the first mode of three passes has linear part of $K$ equal to $a(2-1/2)^2(r-1/r)/2$. Hence at $a=.5$ the sum-arm slope is $-.234375$ per radian. [Direct probability products](pairing-words.csv) give 1.00720343 at $t=-.05$.

**An earlier failure.** In the forward two-pass word, arm two has effective coefficient $ar^2=1.125$. For $V=4\operatorname{Cov}(Q)-I$ in that arm, $\det V=.68359375$. The [weak tap rule](echo-proof.md#3-one-weak-tap-fixes-the-allowed-interval) would give a negative initial slope of a joint event, $-.04084$. Keep this failure. A positive scan covariance is insufficient for a physical preparation.

**Exploratory follow-up.** Halve $a$ to .25 without changing the matrices. [Tap audit](pairing-tap.csv) now passes on every single arm of the specified one-, two- and three-pass swap words and their reverses on blank. This does not certify arbitrary circuits. The new three-pass sum-arm probability at $-.05$ is still 1.00330482. The two-pass success throughout refers only to the slope test. The example does not prove that other ways of detecting a mismatch need three passes.

## Numerical audit

Run pairing.py and pairing_plot.py as in [Replay](README.md#replay). The full solver applies each inverse and forward operation to the real scan matrix. The derivative calculation multiplies forward words, separates the real-linear matrix into complex blocks, then evaluates the measured bilinear expression in Eq. 2. They agree without using the predicted derivative in the real solver.

* [Step refinement](pairing-step.csv) for three broken passes gives derivative errors .0002241, .00000224, $2.24\times10^{-8}$ and $2.20\times10^{-10}$ for steps from .01 down to .00001 rad. The primary reference calculation separately checks the closed scalar expression against the full matrix.
* [Mixed passive bases](pairing-random.csv) use NumPy seed 3702, 18 trials per model, incorporating equal gains, held-out gain 3, ordinary labels, reflection, and a false cross covariance. Across all 144 comparisons maximum derivative discrepancy is below $5\times10^{-11}$ at step $5\times10^{-6}$. The target was $10^{-8}$. Random passive settings check the implementation. They are neither counts nor an argument covering a continuum.
* The negative controls are formal scan updates. They can fail positivity earlier or at other settings. The chart shows calculated probabilities in the tested marginal only. No samples from an unphysical probability distribution are taken.
