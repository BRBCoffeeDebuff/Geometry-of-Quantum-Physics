# 63T · What one missing tag in four can hide

[Index](README.md) · [Prior work and test design](erasetag-protocol.md) · [Program](erasetag.py) · [Data](erasetag-data.csv) · [Bandwidth](erasetag-steps.csv) · [Bias scan](erasetag-series.csv) · [Replay](README.md#replay)

A pulse is a balanced combination of two colors. A second way of making it uses a pair. Give one pulse to each of two laboratories. Each pair contains both colors, and the two possible assignments occur in coherent superposition. One lab can read its color or mix the two colors before reading. In the usual calculation, the latter result prepares the other laboratory's pulse in a sum or difference of the colors.

**Must a directly prepared sum and a remotely prepared sum have the same response?** If we require that equality, an ideal version of this experiment eliminates the shared [spectral tilt](shuttle.md). Without it, no-signalling alone permits the tilt. At the example bias, losing one remote tag in four can conceal the discrepancy even when every successful tag passes the comparison.

![The direct tilted response differs from the unconditioned pair response. An explicit filter attains the least missing probability allowed by the marginal](erasetag.png)

## The cheapest extra premise

Write $b=\beta d$ where $d>0$ is the frequency separation between identical, disjoint normalized shapes $L,H$. A direct preparation $(L\pm H)/\sqrt2$ has lower-band probability
$$
l=1/(1+e^{-b}).
$$
A fair lottery of $L$ and $H$ has lower probability $1/2$ by support and classical averaging. If the frequency meter responds identically to these different ways of making the same mean spectral profile, $b=0$. It is an extra premise that the preparation can be changed this way. Merely averaging a random phase on the coherent pulse leaves both band powers fixed in **each** trial and still gives $l$. Equality of density matrices already carrying the usual statistical interpretation would settle this by assumption.

## What the remote experiment assumes

Take the joint amplitude $(L_AH_B+H_AL_B)/\sqrt2$. At the setting where both resolve bands, assume exchange symmetry of the apparatus and perfect anticorrelation with exhaustive readings. Thus A has lower probability $1/2$. Now let B measure the sum and difference. This requires a phase-controlled frequency converter or an equivalent reference. It is not part of a strictly time-translation-invariant detector operating on B alone.

Suppose that for each identified sign the conditional low probability at A is that of the **direct** signed superposition. This includes the ordinary amplitude contraction with the nominal B bra and equivalence of preparation routes for this event. No probability for either sign has been supplied. Both signs give $l$, so if they exhaust B's outcomes, the unconditional low probability at A is $l$. Independence of the A marginal from B's choice then requires $l=1/2$. Within the classified family this pins the entire frequency rule. This is a specialization of the [earlier steering arguments](erasetag-protocol.md) to a single event with a prespecified alternative family.

### The exact price of a missing result

If a fraction $m$ of all remote signs is missing, total probability instead requires
$$
1/2=(1-m)l+mu,\qquad 0\le u\le1 .
$$
Therefore
$$
m\ge 1-\frac1{2\max(l,1-l)}=\frac{1-e^{-|b|}}2 .
$$
At $b=\log2$ the direct reading is $2/3$ and at least 25% of the tags must fail. Equivalently, for $m<1/2$, a model satisfying those ideal premises has $|b|\le-\log(1-2m)$. With experimental uncertainties replace $1/2$ by the allowed marginal interval and $l$ by the interval covering both conditional rates. The possible unconditioned low rate then lies between $(1-m)l_{\min}$ and $(1-m)l_{\max}+m$. Use the upper bound on $m$ for the most permissive test. Never delete the missed group.

## Two counterexamples from ordinary optics

**Change the source interpretation.** Map each nominal wave to the normalized result of multiplying its amplitude at frequency $\omega$ by $e^{-\beta\omega/2}$. For a joint pure input use the product of these factors and normalize the whole state once. Treat actual lotteries as mixtures of separately prepared pulses. Follow this input assignment with ordinary quantum measurements. The assigned state is fixed before choices of the settings. For any complete local readout on B, summing its effects gives the identity and leaves all of A's statistics, including timestamps and failed reads, unchanged. On independent pure products the assignment factorizes. It gives the tilted direct event probabilities.

On the anticorrelated pair the two alternatives get exactly the same factor on the band labels. For identical finite band shapes the additional dependence on within-band offset is common to both labels in each lab. Thus the balanced pair on the labels survives. The complete sum/difference measurement gives conditional low probability $1/2$ on both signs. The equality to direct preparation has failed. This is a consistent alternative calibration of nominal **source** labels. It is not a deterministic nonlinear quantum operation on an unknown input. Independent optical calibration may rule it out immediately.

**Change the remote detector.** Keep that same balanced pair. For $b\ge0$ put a filter with intensity transmissions $(e^{-b},1)$ in front of B's ordinary sum/difference analyzer in the $L,H$ order. Report losses too. On both valid signs A has lower probability $1/(1+e^{-b})$, since its lower component is paired with the higher color at B. All losses put A in the higher band. The missing fraction is exactly $(1-e^{-b})/2$. For negative $b$ interchange the colors. The unconditioned result remains balanced. This attains the bound on equality of **successful event probabilities** while violating the assumption of a complete ideal remote sorter.

## Replay and instrument comparison

Run **python3 -B erasetag.py** here. An independent linear program on six joint event probabilities allows unknown tag weights and arbitrary responses on misses. Its solution agrees with the filtered joint-amplitude calculation to $10^{-8}$ on the [fixed and held-out biases](erasetag-data.csv) and [full scan](erasetag-series.csv). The [finite-width calculation](erasetag-steps.csv) uses translated uniform spectra of width $1/8$ at separation one. At 4,096 cells the tilt normalizer agrees with its integral to $2\times10^{-11}$. The sum and difference mix corresponding offsets. A general dispersive converter needs its own calibration.

| Prediction at $b=\log2$ where applicable | Direct low, either phase | A low, B resolves bands | A low, B mixes | B missing when mixing |
|---|---:|---:|---:|---:|
| Ordinary calibrated inputs | 1/2 | 1/2 | 1/2 | 0 |
| Impose tilted direct law and complete nominal steering | 2/3 | 1/2 | 2/3 | 0 |
| Change source interpretation | 2/3 | 1/2 | 1/2 | 0 |
| Change source and filter B | 2/3 | 1/2 | 1/2 | 1/4 |

The second row fails marginal independence, so reject that combination of premises. An apparent dependence on remote choice in a real instrument would first call for checks of timing, source correlations, pair identification and readout. The final two rows show why the unconditional rates and all missing outcomes matter.

Use 20,000 independent trials per setting with separated random choices, source and converter calibration, labeled launches and uncompensated count logs including dark, incomplete and multiple records. The five primary rates include both direct signs separately. Invalid local reads score zero. Calibrate recovery, leakage and bias independently to within 0.005 per rate. For a specified row the family sampling risk of any discrepancy above 0.025 is at most $10e^{-16}$. Inspect unconditional local timestamps and outcomes under remote choices as a separate diagnostic. The score bounds assume no adjustment of settings to the observed samples. The pair calculation uses entangled preparations and ordinary measurements for the counterexamples. A classical product of independent powers does not provide the asserted steering resource.

One identified equality fixes a parameter in the restricted model. This is leaner than reconstructing all measurements by [27T](../WaveHistory/reference-proof.md) but leaves far more unproved. We should check whether the geometry of the wave supplies a reason for that equality or the zero slope independently of remote preparation.
