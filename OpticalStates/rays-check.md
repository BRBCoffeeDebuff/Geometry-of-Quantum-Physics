# 36A · A six-port test for a superposition of different totals

[Explanation](rays.md) · [General derivation](rays-proof.md) · [Sources and fixed comparison](rays-protocol.md) · [Replay](README.md#replay)

## Build the matrix

Use signal amplitudes $z_1,z_2$, a coherent reference $w=1$ and an auxiliary sharp input of occupation four, tracked with variable $y$. All other inputs are empty. In the first four input columns use the six output rows
$$
 y/\sqrt6 \ \pm i x/\sqrt2,\qquad x=z_1,z_2,w .
$$
The columns are orthonormal. Complete them with two more orthonormal columns. The two extra inputs are vacuum so the choice of completion is immaterial. Require exactly one excitation in each of six outputs. The product of the six linear forms is $\prod_x (y^2/6+x^2/2)$. Its $y^4$ coefficient is $(z_1^2+z_2^2+w^2)/72$. Ordinary quantum optics multiplies by $\sqrt{4!}$ for the assigned auxiliary input and by the coherent normalizations. Squaring gives
$$
 p(z_1,z_2)=\frac{\exp[-1-|z_1|^2-|z_2|^2]}{216}
 |1+z_1^2+z_2^2|^2 .
$$
Equivalently this is the projection onto $(|00\rangle+\sqrt2|20\rangle+\sqrt2|02\rangle)/\sqrt5$ with scale $5/(216e)=.00851573$. No hidden-sector or collapsed-state rule enters the calculation. A random relative phase between the first signal and the reference eliminates their cross term. A sampler based only on powers gives equal rates at the two settings.

## A possible measurement

Supply one calibrated four-photon input per declared gate, the independent phase-locked reference of mean occupation one, the first coherent signal with mean occupation one and the other modes empty. Use a stable calibrated interferometer with the specified columns. Randomly interleave phase zero and $\pi/2$ with equal sample sizes. Keep the full joint number records, including misses and all other patterns. A success requires exactly the specified six readings in the gate. The source definition, any herald and the population of trials must be fixed before looking at results. Analyze failure to prepare the input and its rate as well.

Compare the difference of empirical success rates, phase zero minus quarter-turn, to .00125310447. The coherent prediction is .00250620895 and the phase-erased prediction is zero. Above the threshold reject equal rates. Otherwise reject the specified ideal contrast in the binary test. Neither alternative has to fit an intermediate measurement. If the absolute adverse bias is at most .0001 per setting and launches are independent, the directional Hoeffding risk is at most $\exp[-L(.00125310447-.0002)^2]$ using unrounded quantities, with $L$ launches per setting. [4,152,435 per setting](rays-test.csv) suffice for .01. This is a conservative sufficient size. Only this contrast is primary.

Loss and imperfect discrimination of one from several photons can overwhelm this contrast. Measure the response matrices with independent sources, pulse overlap and coherence with separate interference scans, and transmission and phase with classical probes. Include stray photons, extra source occupations, losses, timing jitter, the coincidence window, dark responses, recovery and missed gates in the nuisance budget. A raw half-efficient detector in each exit would retain only $1/64$ of the exact six single registrations even before false positives. Use independently measured intervals to redesign the test if necessary. A loss of contrast can reject the specified source and circuit calibration. The same contrast is predicted by standard quantum mechanics. No experiment is reported.

## Independent calculations and failure controls

[The simulation](rays.py) builds a passive extension and propagates normalized number inputs into the six distinct output slots. It discards a path once two assignments land in the same output, since that path can no longer give the selected pattern. All remaining paths are summed before squaring. The result is compared with coefficient extraction on polynomials. The comparison is deterministic, with no trials simulated or fitted parameters.

* [Core table](rays-data.csv) and [phase scan](rays-phase.csv). Reversing the sign of the quadratic term interchanges the bright and dark settings. Blocking the signal column and monitoring the unused output removes the phase contrast. These circuits are independently completed to unitaries.
* [Truncation and phase grid](rays-refine.csv). Total signal degree at most two is exact for this pattern since the auxiliary already supplies four. A cutoff retaining only zero and one fails. Two phase points separated by a half-turn repeat the same answer. Three equally spaced phases already recover the erased mean in this scan.
* [Independent one- and three-mode cases](rays-extra.csv) include a cubic with complex roots and a held-out three-mode quadratic mixed with constant and linear terms. Absolute errors below $10^{-9}$. [Swap control](rays-swap.csv) shows a negative value on a joint test despite legal individual responses. The full proof of that failure holds for every product column.
