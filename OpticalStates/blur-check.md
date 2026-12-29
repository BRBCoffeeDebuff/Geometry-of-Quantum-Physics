# 37D · Readout, reference cost and sensitivity

[Overview](blur.md) · [Mathematics](blur-proof.md) · [Prior work](blur-protocol.md) · [Code](blur.py) · [Plot](blur_plot.py)

## Primary experiment

Use measured displacement coordinates. Consider a single excitation before common power transmission $a=.5$ and amplitude gains given by $M=\mathrm{diag}(2,1/2)$. The input scan in this model is $Q_X(y)=(1-a+a|y|^2)e^{-|y|^2}$ in $d^2y/\pi$. A physical label in front of the final loss is the commanded label divided by $\sqrt a$. Verify the incident state, gain, phase and loss with independent calibration runs.

The [comparison](blur-proof.md#1-an-exact-recipe-using-ordinary-waves) uses $s=2$, so $\kappa=2$. The target adds $U$ of covariance $I$ to the unfamiliar input, compensates by subtracting $MU$ on output, and adds a further independent detector offset of covariance $MM^T$. The target is different from simple compensation alone.

For the ordinary-wave test draw $Y$ with density $Q_X$ and an independent $r$ of density $G=e^{-|r|^2}$. In this example one can generate the squared radius of $Y$ as a mixture of unit-rate exponential and shape-two gamma variables with weights $1-a,a$, with uniform angle. In a real application an unknown input scan must be independently estimated or sampled, with its uncertainty propagated. Counting one binary detector response does not provide such a sample.

* Launch ordinary label $Y+r$. Set the final detector reference to $2Mr$. In the broken configuration use a fresh independent $r'$ instead of $r$ for the setting. All single-setting marginal laws agree. Independent draws avoid dependence between trials that can occur when permuting a fixed data set.
* Measure silence on every launch. Monitor clipping, relative phase, common noise in the random commands, detector recovery, dark background and lost gates. Calibrate actual label and detector variances and their cross-covariance using the recorded random draws. Keep the total systematic allowance within .001 per prediction. This bound has not been demonstrated experimentally.
* [Binary decision](blur-test.csv). For one blinded choice and independent trials, select matching above .17930735, independent settings below, and report a tie as inconclusive. The gap is .11650536. Hoeffding's bound gives $\lceil\log(100)/[2(.11650536/2-.001)^2]\rceil=703$ launches for at most .01 directional risk. This excludes calibration and learning $Q_X$. It separates the two controller designs. It is not a sample size for testing exact equality of the two sides of (2). For example, estimating the difference of two independent proportions within .01 statistical error with 99% simultaneous coverage by separate Hoeffding bounds requires $\lceil 2\log(400)/.01^2\rceil=119{,}830$ launches per side. The systematic budgets are additional.

## Prediction and independent calculation

Ordinary squeezed-state optics for the target gives $C=MM^T$, $A=(2-a)I+(a+2b)C$ and

$$
p_b=\frac{2}{\sqrt{\det A}}\left[1-a\operatorname{tr}(CA^{-1})\right]
$$

from the [single-excitation transform](calibrate-check.md). Use $b=0$ for sharp, $b=\kappa$ for matched, and $b=s(1+\kappa)$ for independent settings. For the last value the offset relative to the ordinary label contains $(\kappa r'-r)-Y$. Including the Gaussian factor in the density of $Y$ gives width $(s-1)(\kappa^2+1)+1=s(1+\kappa)$. The predicted probabilities are .29490211, .23756003 and .12105467 respectively.

[Independent implementation](blur-data.csv) integrates the measured ordinary-wave probability against the two random labels with Gauss–Hermite quadrature. The input polynomial separates into two one-coordinate contributions in singular directions. At 12 nodes it misses by .000828 on the $s=1.25$ shuffled test. At 512 per coordinate all held-out widths and rotated controls pass the $10^{-8}$ absolute goal. [Matrix checks](blur-cov.csv) use a rotated gain 1.3 as well as gain two. [Bounded scalar controls](blur-witness.csv) give amplification $e^4$ at frequency two and half the threshold width on the fast axis. They test the convolution argument alone.

## Cost and limits of inference

At $s=2$ the mean squared incident label is $s+a=2.5$ and the commanded final setting costs 8.5 in the same displacement units. The added independent blur alone contributes 4.25. Physical action needs the independent calibration and loss correction. Gaussian tails mean no fixed maximum command is guaranteed.

For this input $\Pr(|Y+r|>R)=e^{-R^2/s}(1+aR^2/s^2)$ by radial integration of its smoothed scan. The [budget](blur-budget.csv) shows .0010064 outside radius four and $8.38\times10^{-8}$ outside six at $s=2$. Results on a bounded calibration region alone therefore leave an explicit residual even if all points inside it are known.

[Sharp comparison](blur-stability.csv). With $s=2$ and gain two, a uniform integrated discrepancy $10^{-4}$ gives only the trivial upper bound one on sharp probability error. Even $10^{-8}$ gives .63118 from the angular estimate. A disruption that merely adds a fixed unit output displacement with probability $\eta/2$ costs at most $\eta$ in integrated error. At $\eta=10^{-8}$ this particular sharp difference is just $9.05\times10^{-10}$. Hence the upper bound is not an error forecast. A 1,024-point angular rule checks adaptive integration to $10^{-10}$. None of the deterministic grid nodes counts as a physical trial. Replay blur.py and blur_plot.py as in [Replay](README.md#replay).
