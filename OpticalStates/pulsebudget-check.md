# Precision and limits of an average-action experiment

[Guide](pulsebudget.md) · [Protocol](pulsebudget-protocol.md) · [Proof](pulsebudget-proof.md) · [Solver](pulsebudget.py) · [Plot](pulsebudget_plot.py)

From the root, with the [optical environment](README.md#replay) and assertions enabled.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/pulsebudget.py
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/pulsebudget_plot.py
~~~

## Numerical audit

[Candidate mixtures](pulsebudget-data.csv) solve four scalar conditions for two strengths and a supporting line. Their slopes must match the derivative of each conditional score, the affine bound must have the same intercept at both strengths and either the mean full rate is .8 or the score is $r-C$. The root solver has residual below $10^{-10}$. [Joint records](pulsebudget-record.csv) give silence, individual and joint reports, including the high idle rate for the second objective. The small rounding in the proof's rational examples is deliberate. Its [proof checker](pulsebudget_exact.py) uses neither the root solver nor the finite grid.

[Independent mixture program](pulsebudget-grid.csv). On $[0,16]$ and thresholds 0 to 15, form every conditional $(r,C)$ pair, retain the planar hull vertices at each intensity, and optimize a distribution over these points under normalization and the mean budget. For the coincidence minimum also require $r=.8$. This restricts the available policies and gives upper approximations to the infimum. At step .2 the excess above the lower certificate is .000509. At .002 it is $5.2\times10^{-8}$, within target. The calculations for mean budgets 1, 3 and 10 use step .05 only. No accuracy claim at $10^{-7}$ for those different optima. [Flashes](pulsebudget-flash.csv) give one explicit failed rare-bright strategy and a successful low-coincidence strategy without a budget. All quadratures are deterministic. The continuum enclosure has no sampling assumption.

## A conditional instrument design

Randomly interleave the three settings of [45S](separate-check.md). Use 24 independent equally spaced phases per arm. The [proof](pulsebudget-proof.md) tolerates arbitrary strength fluctuations and labels known to the detectors for each launch, with a fixed setting-independent distribution. Require independently established $\mathbb E\min(\mu,13)\le3.81$. At ideal control the score limit is then $.504+.038833265(3.81)<.651955$. Allocate .001 to residual phase error in the score. Use the conservative null bound .653 before the additional .002 error per measured probability. Monitor phase leakage, local mode changes, dark rates, recovery, timing and remote-setting dependence as in 45S. Keep every launch.

With 800 independent launches per setting, reject only for $\widehat r-\widehat C>.7255$. Use the same [reference records](separate-record.csv) giving at least .79827 before rate bias, including .8 efficiency, .0002 dark probability and up to 1% photon pairs. Example ordinary laser counters have conditional click probabilities $1-(1-.0002)e^{-.8\mu x}$ for intensity fraction $x$, independent given $\mu$. Average their **conditional** coincidence over the distribution. No fluctuation fit is used by the test. The Hoeffding bounds [in the table](pulsebudget-test.csv) use $\exp[-2ng^2/1.5]$ with $g=.7255-.653-.004$ and $.79827-.7255-.004$ respectively. They give size below .00671 and miss below .00645, conditional on the calibration. Serial dependence would require a different analysis. No pilot or experimental data have been taken.

**What could justify the budget?** A physically enforced bound on delivered action suffices. Under an independent calibration experiment suppose a trusted monitor has outputs in $[0,13]$ whose mean upper-bounds the capped action up to .02. If its sample mean is at most 3.50, Hoeffding with 6,000 independent launches bounds the risk of falsely certifying 3.81 by $\exp[-2(6000)(.29)^2/13^2]<.00256$. With the same stable source this adds at most .00256 to false rejection. Failure of the calibration is inconclusive. The stated miss rate above concerns the optical test conditional on valid calibration. This budget check is an illustration with a **postulated** monitor response. It does not assert a noisy saturated photometer has that property.

Ordinary finite samples cannot give a uniform upper confidence limit on an unbounded mean with no tail assumption. For any finite $N$ a sufficiently rare extra pulse class will occur with arbitrarily small probability in those $N$ trials while its strength can raise the mean without bound. Capping solves that statistical issue. Deriving a suitable physical monitor response is a separate question.
