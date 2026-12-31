# 43I · Equal small triangles, unequal finite returns

[Plan](framecurve-protocol.md) · [Proof](framecurve-proof.md) · [Calculation](framecurve.py) · [Figure](framecurve_plot.py) · [Replay](README.md#replay)

## Checks

Use the spin and fermion matrices of [43C](twodrives.py). Weights and angle are fixed in the [protocol](framecurve-protocol.md). No fits or random seeds enter.

* [Triangles](framecurve-triangles.csv) use the eigenphases of the product of the two internal rotation matrices. In each factor the squared local distance is $2\gamma_*$ times the sum of squared eigenphases. Add the factors. The generated connected subgroup is totally geodesic for the product metric because its Lie algebra is closed under brackets. At step $1/128$, both estimates of curvature differ from $\pi$ by less than .0001, including the sheared and stretched basis. This is a limit with an $O(t^2)$ truncation error.
* [Four drives](framecurve-data.csv) act on occupied levels, without using curvature in the simulation. Multiply independent one-edge determinants and sum energies from particle and hole levels. Against the exact finite energy formula errors are below $10^{-9}$. At the specified rotation the energy in B is .229744 in units of $\hbar\omega_0$. Treating the channels as one spin predicts .631199 for the blank, missing both alternatives. The held-out half angle gives .606531 and .660335 respectively.
* [Refinement](framecurve-resolution.csv) at 12 levels on each side shows the energy error dropping from 5.07 at 24 Fourier points to below $10^{-9}$ at 32. Increasing the level cutoff independently from 12 to 24 at 256 Fourier points changes the primary blank by less than $10^{-9}$. [Angle scan](framecurve-angles.csv) is a deterministic plot.

## Primary comparison

On a ring or a calibrated simulator start with the two-species filled reference in each copy. Apply a cosine rotation about the first axis and a uniform rotation about the second, in the signed order of [43C](twodrives-check.md). The angle factors for both must be the same square roots of the copy weights. At first peak angle one and second angle $2\pi\sqrt2$ record the **entire** blank pattern, including holes. Allow no discarding of unreadable runs. Verify overlap and losses with separate excitations and interleaved exact inverse controls. The uniform rotation costs no excitation energy on the vacuum. The required control hardware can still consume work.

For independent trials classify A at or above a blank fraction .8992724 and B below. With hard probability bias at most .02 per model, 354 trials suffice by the one-sided Hoeffding bound for size and miss each below .01. [Other bias levels](framecurve-sampling.csv) are for sensitivity. Only this setting decides. Such a test presupposes the specified two possible couplings. Independent additive waves also cancel. Classical rotations can leave a residual, but a probability for the exact occupation pattern requires a readout model. The predicted records already follow from ordinary quantum dynamics.
