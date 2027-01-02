# 51G · Can a late sign certify the weight of the one-photon sector?

30 December 2026 UTC · [Source c9fa4c4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c9fa4c4335fc10cdac8c50158e168521ef40ef25) · [Plan](../RESEARCH_PLAN.md)

## Premises and comparator

Invert the independent part of [51F](paidcurve-proof.md). Fix the source at the entrance to a trusted, single-pass encoder with phase slopes $-1,0,1$ inside a uniform common-phase average. Same preparation and no reference correlations or label channels outside the accounted modes. All arms of the message including clock pass the designated boundary. An arbitrary measurement fixes a classical record before the axis disclosure. Use only the three smallest count sectors to bound the single-photon probability from below. Test whether a **clipped** energy statistic suffices, since finite samples of an unbounded number cannot certify its mean without tail assumptions. Compare a monitor alone, conventional photon counting and an outside-reference or leaked-label failure.

## Prior work

[Van Himbeeck et al., Quantum 1, 33](https://doi.org/10.22331/q-2017-11-18-33) apply energy constraints to prepare-and-measure tasks. [Rusca et al., PRA 100, 062338](https://doi.org/10.1103/PhysRevA.100.062338) implement an energy-bound test. [Prepare-and-measure scenarios with photon-number constraints, Fig. 1](https://arxiv.org/abs/2412.13000), [published](https://doi.org/10.1103/glty-kkbp), study discrimination witnesses with count constraints. [Benchmarking single-photon sources from auto-correlation, Eqs. 7 and 28](https://doi.org/10.22331/q-2022-12-13-875) already bounds one-photon probability from light counters with finite statistics. A calibrated counter resolving individual photons can also measure this directly. Seek only the implication of the sign task for the **same source**, its calibration needs and whether it simplifies verification. The literature search is not exhaustive.

## Fixed design

Target $p_1>0.80$ at the stated input. Independent stationary launches. Choose exactly 2,000,000 randomly interleaved monitor trials with a matched tap-free diagnostic path covering all modes. Count all detections up to three. Assume binomial thinning efficiency at least .900 and no undercount beyond it. Require a one-sided upper confidence limit on the true clipped mean at most 1.010. Use Hoeffding with .005, save .005 for simultaneous physical calibration failures. Score 50,000 other trials, 4,096 uniformly spaced axes modulo $\pi$, fair sign. Assume trusted angle error at most .001 radian with no other side channels. One upper binomial tail at .04. Count missing sign records as failures and missing monitor records as three. Do not replace power by conditional power on retained trials.

For feasibility forecast one photon per launch, monitor efficiency .901, ideal four-port mixer plus common .96 through efficiency on score shots. Include independent dark probability at most .00025 per port, at most .001 chance of a missing score, monitor otherwise ideal. Demand joint power at least .9 under that forecast. Check tails independently to $10^{-8}$, control high-count outliers and challenge the need for the sign detector against the monitor's own information. No fitted settings or subgroup tests.

## Queries

~~~text
1 certification definite photon number prepared from mean energy and near optimal task phase guessing accuracy dimension witness photon source energy constraints semi device independent self testing
2 site:arxiv.org coherent states mean photon number source certification prepare measure guessing phase self testing single photon nonclassical energy bounds state discrimination performance Van Himbeeck
3 site:arxiv.org certification single photon source photon number probability lower bound from mean photon energy discrimination receiver optimal phase estimation quantum witness precision
4 site:arxiv.org semi device independent energy constrained preparation quantum communication witness bosonic mean photon number nonclassicality photon number probability classical statistics vacuum projection
5 site:arxiv.org single photon self-test optical resource phase low energy classical boundary vacuum task Haar randomness nonclassical witness Poisson probability
6 site:arxiv.org certify single photon weight nonclassicality witness prepare-and-measure energy cap correlations phase rotations semi device independent mean energy van Himbeeck phase optical dimension witness 2026
7 site:arxiv.org single-photon weight lower bound observed guessing probability Haar phase witness prepare-measure randomized phases quantum nonclassical photon-number statistics heralded
8 site:arxiv.org optimal profile optical energy low photon number vacuum probability single photon certification semi-device-independent self-testing phase estimation harmonic response average photon number
~~~
