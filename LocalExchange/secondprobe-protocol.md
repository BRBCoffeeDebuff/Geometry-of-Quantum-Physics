# 83J · How close to one certain photon can an exact mean conjugator get?

1 January 2027 UTC · [Source e3a09182](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e3a09182011c362c4cb114cd74f81de49afea281) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

Take the single reversed oscillator of [83I](turnnoise.md). Require $\langle b\rangle=\langle a^\dagger\rangle$ on all finite-mean input states and the least possible vacuum mean, one photon. No Gaussianity, displacement covariance or independent additive noise. Let $H_n$ be the output mean number on input $|n\rangle$ and $p_1$ the probability of one photon on vacuum. Try to force $p_1$ towards one by rare large outputs. Does the second probe $H_2$ alone obstruct this? Find an attainable bound, preferably even under $H_n\le C(n+1)$ on the entire ladder. Compare with the Gaussian conjugator. Decide separately what a finite measurement can reject.

## Screen

* [Cerf and Iblisdir (10)–(13)](https://doi.org/10.1103/PhysRevA.64.032307) give an attaining Gaussian conjugator. [Kouznetsov et al. (5), (8)–(9)](https://arxiv.org/pdf/cond-mat/9407011#page=3), [published](https://doi.org/10.1103/PhysRevA.52.1665), use number-state projections to constrain amplifier noise. [Caves et al. (3.20), §IV A](https://arxiv.org/pdf/1208.5174#page=20), [published](https://doi.org/10.1103/PhysRevA.86.063802), assume the characteristic function law for a phase-preserving amplifier. A conjugate first moment alone has no such law.
* [36J, all coherent means and the high-level counterexample](../OpticalStates/minimum-proof.md) already places rare weight on a large level with a failure at input two. Its exact saturation gives uniqueness after undoing a canonical squeeze. A conjugator has no such unitary inverse. [83I](turnnoise-protocol.md) fixes the response and the meaning of a count.
* Search covered nonlinear gain and added noise, weighted shifts, conjugate channels, equality and non-Gaussian output laws. Limited access to some abstracts and unhelpful keyword matches. No exact all-input single-count extremum identified, no priority inference.

## Checks

Use $H_2\le 6,12,99$ as comparisons, $7.3$ as a fractional held-out bound and the Gaussian $H_2=3$ as a control. Check ladder orthogonality, both senses of every transition and compressed number directly using an independent matrix calculation. Test exact versus approximate response on a coherent input. Try the vacuum swap, a rare large output and deliberate dephasing as controls. Reject a construction for residuals above $10^{-9}$ after convergence. Test the guessed thermal law and the claim of a uniform gap without an independently fixed resource bound. If the full bound is open, state the proven range. Give one calibrated finite discriminator including nulls and coincidences.

## Search log

~~~text
"phase conjugation" "non-Gaussian" added noise first moments vacuum minimal uniqueness amplification coherent state phase conjugating arbitrary operation
"phase-conjugating" channel "first moment" non covariance added noise optimality number states amplifier operator weighted shift
"quantum-limited" "phase conjugation" saturation noise uniqueness arbitrary channel input-output first moment photon statistics noiseless vacua
"quantum amplifier" "phase conjugating" first moment "nonlinear" noise gain vacuum all coherent states photon number minimum Kouznetsov
"bosonic" amplifier photon statistics "first moments" "weighted shift" unitary dilation anti linear phase conjugated state gain noise quantum limit
"linear amplifier" phase-insensitive saturation minimum added noise uniqueness thermal cavity Caves unit gain non-Gaussian noise characteristic function phase conjugate
"phase conjugate" "quantum amplifier" minimal added noise bound photodetection probability spontaneous parametric amplification singular non-Gaussian channel output vacuum first moments
phase conjugating amplifier non Gaussian displacements unitarity minimum noise uniqueness saturation phase covariance bosonic coherent states first moment transition probability
phase conjugating amplifier nonlinear lower bound output vacuum distribution photon statistics gain transparency one photon input 2 photons response
"phase conjugation" "photon number" "non-Gaussian" arbitrary noise channel occupation thermal uncertainty phase conjugate coherent states amplifiers
"quantum-limited" "phase-conjugation" equality output "vacuum" noise minimum channels arbitrary state coherent conjugator NOT photon addition
quantum oscillator channel mappings number ladder conjugate canonical operators moment problem subnormal operator "phase conjugation" weighted shift creation compression dilations
linear quantum amplifiers additive phase conjugator first moment only covariance channel saturating noise commutation relations constraints photon number vacuum noise nonthermal
"noise" "phase conjugation" bosonic "coherent states" universal not operation time reversal continuous variable optimality noise bound measure prepare uniqueness number distribution Cerf Iblisdir
"nonlinear amplifiers" lower noise bounds Kouznetsov gain amplitude arxiv Caves  phase conjugating output photon counts exact law
site:arxiv.org nonlinear amplifiers lower bound noise phase conjugate gain first moment all coherent inputs amplifier added noise stimulated spontaneous arbitrary output channel non-Gaussian
"phase conjugate" amplifier "phase-preserving" "noise" output statistics non-Gaussian phase covariance Caves Combes quantum limits number fluctuations higher moments amplifier
"bosonic" linear phase conjugating quantum channel non-Gaussian additive phase covariant one photon bound vacuum conjugate number distribution Fock inputs phase contravariant covariant under phase transformations
~~~
