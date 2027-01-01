# 78F · A counter that sometimes fires

[Index](README.md) · [Prior work and test design](softlamp-protocol.md) · [Program](softlamp.py) · [Data](softlamp-data.csv) · [Proof](softlamp-proof.md) · [Rational checks](softlamp-cert.csv) · [Mesh](softlamp-mesh.csv) · [Search](softlamp-search.csv) · [Samples](softlamp-samples.csv) · [Failures](softlamp-controls.csv) · [Trials](softlamp-trials.csv) · [Replay](README.md#replay)

**A receiver need not have a sharp threshold.** It can respond to dim pulses sometimes and to bright pulses more often. Give all three receivers the same rule, and allow them to toss their own independent coins. Even then the best a prearranged continuous field can do after a secret uniform three-path rotation is exactly **six sole marks in seven attempts on average**. In the remaining attempts either nobody reports or several do.

The field can have arbitrary brightness and arbitrary overlapping wave shapes. The response curve can change between attempts. The result requires that a higher local action never reduces the chance of firing, that the same curve applies at all three ports given common causes, and that the remaining coins are independent. These are physical hypotheses. There is no known universal fact about detectors that imposes them all.

![Different response curves and their exact integrals over clipped triangles, with the six-in-seven ceiling and a 95 percent photon reference.](softlamp.png)

## An example to keep in mind

Light enters in one shape. Normalize its total action to one. A fresh uniform complex unitary makes its three fractions uniformly distributed over a triangle. Let a receiver light if it gets at least $3/7$. Then the probabilities of a blank, a single mark and several marks are $4/49,\ 42/49,\ 3/49$. If the chance of lighting instead rises linearly from zero at .28 to one at .56, the single-mark probability is about .79836. Even a very steep linear rise over an interval of width .008 around $3/7$ gives .857095, slightly below $6/7=.857143\ldots$.

Why should this hold for *every* rising curve? **A new mark helps only if neither neighbor would have made one.** If one other would have lit, the extra mark spoils the result. That observation allows us to test the best possible curve by slightly changing its height.

## Two arguments of different strength

1. **A short bound.** Imagine replacing each probability at or above a half by “yes” and each lower probability by “no.” This is a common sharp cutoff. Whenever that gives a blank or multiple, the true probability of a sole mark is at most a half. For example, with two probabilities at least a half, turning the third probability from zero to one cannot raise the maximum above a half. Check the corner values because the expression is linear in each individual probability. [78A](threeports.md) forces a rounded failure at least once in seven. Thus even this quick argument forces real failure at least once in fourteen.
2. **The sharp result.** The [full proof](softlamp-proof.md) uses that first estimate to locate the half-response of a hypothetical better curve. A uniform optical rotation turns arbitrary overlapping shapes into a mixture of triangles with corners removed. On each triangle, fix one brightness and vary the response to it. The gain from doing so changes sign only once in the upper range. An optimal curve must therefore rise directly to one there. In the lower range even the most favorable permitted variation cannot help by firing early. The putative better curve must be a sharp cutoff, which is impossible by the earlier bound.

We optimize over unknown functions. The calculation uses no fitted parameters. The second proof is longer, but removes the hard-cutoff premise completely for this one statistic. It does not automatically transfer [78B's entire blank and multiple tradeoff](quietpair.md) to probabilistic receivers.

## What breaks it

Three coins with identical one-in-three firing probabilities would give $4/9$ sole marks if independent. Pick **one** index uniformly and allow just it to fire. Each marginal is still one third, yet now exactly one reports every time. The required independence given the common response has disappeared. Conditioning on the chosen index instead makes the three local rules different. Three unequal prearranged cutoffs on an isotropic field can do the same. A double-mark veto at the optimal hard threshold gives $45/49$ sole marks. All these counterexamples are retained.

A shared *common* random cutoff chosen in advance is harmless because we can condition on it. On the narrow ramp example it gives .857031 in place of .857095 for independent local coins. Pooling over a common cause and drawing separate coins are different experiments.

## What an instrument would have to establish

For each scheduled gate log the path settings, the three simultaneous raw flags, failures to report and recovery history. Test rise and interchangeability with calibrated pulses scanned in action, mode shape and timing. Challenge residual dependence by driving the ports together and separately, including saturation, crosstalk, dead time, dark counts and joint readout. Independently check the mixer across all admitted modes, the source, losses and timing isolation. The independence and common-law premises given **hidden** causes are stronger than laboratory agreement of marginal curves. A violation challenges the combination of premises. In particular this is no rejection of arbitrary classical waves with additional electronics.

The closest simple comparison uses one photon in any three-mode state, passive lossless mixing and uniform net efficiency .95. Summing the three output probabilities gives .95 by conservation of trace. The other .05 are blank and there are no ideal multiple reports. Ordinary independent semiclassical Poisson detection with no dark counts and linear common efficiency would instead give $\mu e^{-\mu}\le1/e$ for total mean $\mu$. The new wave bound allows much more general nonlinear responses. With a known balanced splitter and one populated input, the [existing identical-receiver calculation](softlamp-protocol.md) already suffices. The present reason to randomize is to allow arbitrary fields in **all** input paths.

Allow .002 per trial in adverse probability conditional on the past, including mixer errors, readout, source contamination and multiple photons in the reference. Reserve .001 for joint calibration risk. If using [78E](sixdials.md), condition on the three private coins drawn in advance. They give possibly different deterministic upper sets, so the finite control bound still applies, including choices of open endpoints. Its earlier example budget exceeds .002. A finer mesh or tighter calibration would be required to use that certificate here.

With **16,384 scheduled launches**, reject this wave model at **14,214 or more sole reports**. The exact upper binomial tail at $6/7+.002$ is .000945. At the protected photon value .948 the log miss probability is about $-774$ (natural log), vastly exceeding the target power in this idealized design. The same tails bound conditionally controlled trials by coupling their successive binary events to uniforms. This is one new prospective decision. From 77S through 78F the nominal joint risk allocation is .024. No apparatus data are included.

## Independent checks and a failed argument

Run **python3 LocalExchange/softlamp.py** in the [recorded environment](README.md#replay), seed 78006.

* Piecewise polynomial quadrature split at all response knots and their intersections. Across 63 cases, orders four and seven differ by at most $2.3\times10^{-15}$. A separate mesh of a million triangle cells gives errors below .00024 on the nine reported cases. These deterministic cells are not shots.
* Gaussian QR bases and local uniforms simulate the actual marks. At 262,144 trials the hard single-shape case gave .85907, about 2.8 standard errors **above** the true optimum. All checked samples were within the predeclared tolerances. Settings are shared between curves. The mixed spectrum is a simulation without a tabulated exact comparator.
* We integrated arbitrary staircase rules by cutting boxes against the triangle, then used projected ascent on monotone bin heights. The 198 searches included 11 clipping levels and up to 70 bins. None beat $6/7$. They expose a false shortcut. With 14 bins at $r=.425$ a gradual response reached .68181 versus .67623 for the best cutoff **restricted to bin boundaries**. A discrete optimization cannot simply replace every gradual curve by a cutoff on the same grid. Constant one-third starts can also stagnate at $4/9$. Only the continuum proof certifies the result.
* The polynomial minima used in the proof were checked using rational arithmetic. Numerical derivatives of the staircase objective agreed with the analytic gradient to $1.3\times10^{-10}$.

The conventional photon prediction is still shorter. The geometry limits substitutes for an individual record. It gives no account of the universal size of an excitation. Next ask whether a finite collection of mutually orthogonal paths can remove even monotonicity, and identify what independence of measurement context would cost.
