# 31Z · Two quiet rates for classical light

28 December 2026 UTC · [Source f58527e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f58527e823bb59cf9a662a59bbe5c9038e84d693) · [Apparatus](mask.md)

**Question.** With independent shutters and one counter as in 31Y, which *pairs* of quiet rates are consistent with arbitrary mixtures of classical pulses? Permit correlations, unresolved modes and fluctuations with no upper intensity bound. Use linear, independent Poisson photodetection at fixed classical intensity. Compare a different response law. Decide separately what can be excluded about the light and what has been assumed about the instrument.

## Earlier results checked before derivation

* [Tight inequalities for nonclassicality of measurement statistics, PRA 109, 053710](https://doi.org/10.1103/PhysRevA.109.053710), [Eqs. (6)–(7)](https://arxiv.org/pdf/2310.14263), takes the convex hull of coherent-state responses. Its general method covers the proposed question. [Nonclassical photocounting statistics with a single on-off detector, PRA](https://doi.org/10.1103/pknl-24xd), [Eqs. (19), (22)–(23), (26)](https://arxiv.org/pdf/2601.13869), cites this result as reference 49 and gives the two-efficiency region and the number-state comparison for deterministic attenuation. With only one slot and a recorded random choice to fully block it, the new comparison reduces by affine rescaling to that case. Skip claims of novelty there.
* [Zambra et al., PRL 95, 063602](https://doi.org/10.1103/PhysRevLett.95.063602), [Eq. (1)](https://arxiv.org/pdf/quant-ph/0502060), is the ordinary generating function. [Direct calibration of click-counting detectors](https://arxiv.org/pdf/1611.04779), Eq. (3), fits a linear response with efficiency and dark terms. [Detection-device-independent verification of nonclassical light](https://arxiv.org/pdf/1905.12645), Eqs. (1)–(5) and Fig. 1, exploits covariances with one occupied input mode and fanout. This is a useful alternative apparatus. [Unbalanced Hanbury Brown–Twiss, PRA 109, 033713](https://doi.org/10.1103/PhysRevA.109.033713) uses a joint two-output readout, abstract checked. Preprint links identify the versions used.
* The part worth calculating here is the reduction of a fluctuating **multimode** coherent input under a complete independent random pattern to a sharp region of just two probabilities, one of them averaged over patterns. A scalar intensity with fixed slot shape could miss extremizers. Searched citation neighbors in both directions and recent follow-ups, including optical loss channels and temporal multiplexing. Indexing, inaccessible full texts and new citations are limitations. No priority claim.

## Fixed comparison

1. Find the closure with no source intensity cutoff, and state which boundaries can be attained. Compare with direct pattern sums, random mixtures (seed 3126000), a one-dimensional numerical convex hull or linear program independent of any analytic tangent, and the deterministic two-efficiency special case. Use $d=1,2,4,8$ and held-out $5$, $z=.25,.5,.75,.8,.9$ and held-out .42. Include equality at $d(1-z)=1$, vacuum, high intensity and arbitrary allocation. Require exact probability identities within $10^{-9}$ and numerical hull boundaries within $10^{-5}$ on the checked slice. Keep a naive single-brightness bound as a failure control. Challenge the exponential detector assumption with a classical random threshold.
2. The two 31Y simulations are already observed. Use their stipulated distributions for illustration only. For a **fresh** comparison, use four slots, .8 blocking and .8 efficiency. Primary source is one photon per trial. Check also the 90/10 mixtures and a flat coherent comparator. Use the lower supporting line at uniform-dimmer silence .84 if it exists. Set the decision now. Reject the calibrated Poisson mixture class only for a downward excursion below the line exceeding .004 in vertical quiet probability at $2^{20}$ independent launches per setting. Allow .001 combined vertical bias and require size below 1%, miss below 5% on the primary source. Use a single decision, other cases as sensitivity checks. Simulate new outcomes with seed 3126001 and 99% simultaneous prediction intervals. Account for shutter calibration, losses, dark counts, all misses, source dependence and the distinction between an instrument test and a claim about quantum mechanics.

## Search ledger

~~~text
n6575  nonclassicality click statistics no click probability two different detection efficiencies optimal classical inequalities single on off detector convex hull moment generating coherent light classical bounds multimode
n6576  quantum optics nonclassicality inequalities on off detectors no click probabilities multiple modes unequal splitters fluctuating attenuator statistics multimode phase insensitive
n6577  single pixel nonclassicality witness classical light random patterns attenuation masks on off detector random pixels compressed ghost imaging photon statistics
n6578  click detector nonclassicality detecting classical light fluctuating losses passive attenuation on off Jensen inequality no click probabilities convex hull
n6579  no-click probability convex hull of coherent states tight bounds nonclassicality multiplex photon statistics geometric projection partially calibrated setups
n6580  classical random variable power mean product Bernoulli mask Laplace transform lower convex envelope Jensen sharp bound mean for independent random sampling Poisson attenuation
n6581  nonclassical light moment inequalities click no click probability Chebyshev on off detector attenuation different efficiency coherent light nonclassicality classical bounds Fiurasek
n6582  random mask coherent states no click probability versus attenuator random intensity transmittance classicality multimode nonclassicality time bins joint patterns single pixel camera quantum nonclassicality witness
n6583  "Nonclassical photocounting statistics with a single on-off detector" cited convex hull dark photon attenuation 2026
n6584  "Tight inequalities for nonclassicality of measurement statistics" click detection classicality 2026 multimode attenuation generalizations convex hull
n6585  sharp convex envelope binomial generating function fixed mean Jensen S-shaped inequality fading channel mixture convex hull on off keying photon counting
n6586  tight nonclassicality criteria for unbalanced Hanbury Brown Twiss on off click detection two ports arxiv witness convex hull
n6587  photon anti coincidences classical nonclassical no-click measurement fluctuating intensities unbalanced splitter no click difference Laplace transform classical Chebyshev
n6588  experimental testing classicality no click responses by time bins convex sets classical region coherent light random shutter temporal modulation coarse graining black box detectors
n6589  classicality of click statistics for optical pulse photodetection Bernoulli random transmittance fluctuating losses deterministic loss Jensen gap photon coincidences nonclassicality witnesses multimode
~~~
