# 36U · One drive used twice

29 December 2026 UTC · [Source e81d349](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e81d34972381fc4c6ee7f342260866c7f5f1edac) · [Exchanged preparations](reverse-proof.md)

Can all remaining one-mode freedom in the action of an optical drive be a single loss parameter? Use a fixed centered displacement gain $S=\mathrm{diag}(g,1/g)$ with $g>1$. Assume substitution of equal normalized scans, classical mixing, displacement transport, ordinary rotations and repeatability on the available inputs. Test the single echo $S J S=J$ on a blank with $J$ the positive quarter turn. Do not assume an inverse quantum channel on an unrestricted state space.

## Prior work

* [Unseeded interferometer, Fig. 1 and following equations](https://arxiv.org/pdf/1705.02662#page=2) uses two driven degenerate parametric amplifiers and phase-dependent records with imperfect detection. [Lossy interferometry](https://arxiv.org/abs/1606.08966), [trapped-ion squeezing](https://arxiv.org/abs/1911.05810) and [homodyne inefficiency](https://arxiv.org/abs/quant-ph/0610116) cover related settings. Give the apparatus, phase-sensitive null, energy growth and forward Gaussian predictions full credit as ordinary optics.
* [Weedbrook et al., Eqs. 108–110](https://arxiv.org/pdf/1110.3234#page=20) describe the first and second moments and positivity constraints for Gaussian channels. [De Palma et al., Theorem III.1](https://arxiv.org/abs/1502.01870) consider Gaussian-to-Gaussian maps and the earlier [36T literature](reverse-protocol.md) covers phase covariance and normal decomposition. Quantum channel positivity on every state would eliminate indefinite added noise immediately. Our input range can be restricted. Ask about the normalized scans of **arbitrary available inputs**, including non-Gaussian ones.
* [Gate set tomography, discussion of gauge-variant metrics p. 27](https://arxiv.org/pdf/2009.07301#page=27) and [simultaneous tomography, Theorem 1](https://arxiv.org/pdf/2308.15648#page=5) give prior context for hidden calibration parameters. Affine composition, the Gaussian moment law, the telescoping of a difference under composition and the stationary derivative at a maximum are standard. Check for a minimal echo argument using those facts before invoking general group classifications.
* Searched optical squeezing echoes, loss and calibration, Gaussian transformations on restricted input families, covariance under repeated maps, reversible maps, and affine group actions. Some papers available by abstract or index only. No priority inference.

## Frozen comparisons

1. Try to recover a Gaussian blank scan and the transformation of every available scan by exchanging two recipes as in 36T. Test if the quarter-turn vacuum echo fixes both diagonal terms and if correlations that survive at the echo fail immediately to either side. Verify whether repetition restricts the remaining scalar. Distinguish a law on available observations from deconvolving an arbitrary unknown state into a physical preparation.
2. Compare predicted curves by composition, direct propagation of wave shapes with fixed detection loss, and a separate occupation or wave integral. Include non-Gaussian probes and corrupted correlation, interstage loss and different gains. Target $10^{-8}$ absolute at convergence. Vary angular step and numerical integration separately.
3. Primary: use the second drive with no intermediate rotation and $g=2$. Compare ideal readout to the half-transmission family at a blank input. One quiet bit per full trial, include every launch, midpoint, .002 absolute systematic error and .01 directional risk. Specify fixed and independently calibrated quantities. Treat all other variants as diagnostics. Distinguish fitting one scalar from a prediction at an unused angle or sequence.

## Search ledger

~~~text
n8924  site:arxiv.org reversible maps Gaussian states symplectic group covariance cocycle Gaussian channels Weyl operations rotations affine linear noisy quantum optics time reversal
n8925  site:arxiv.org group of Gaussian channels invertibility symplectic group representation dilation conjugation restricted accessible subset quantum maps covariance noise matrices
n8926  site:arxiv.org continuous variable gate set tomography gauge parameters Gaussian transformations symplectic optical loss estimation coherent states detector efficiency simultaneous tomography rotations
n8927  site:arxiv.org quantum optics identify detection efficiency from squeezed coherent probes quadrature noise gain known single mode tomography setup self-calibration
n8928  site:arxiv.org group cocycle covariance matrices semidirect product Sp(2,R) symplectic rotations Whitehead lemma Lie group affine action group cohomology SL2R
n8929  site:arxiv.org Gaussian superoperators affine covariance positivity restricted set pseudo inverses bosonic Gaussian channels determinant gauge loss symmetry group
n8930  SU(1,1) interferometer two equal squeezers inverse dark echo vacuum output variable intervening phase fringe squeezing loss visibility nonideal detectors quantum optics calibration
n8931  self calibrating quantum process tomography detector loss optical squeezing reversal two sequential phase sensitive amplifiers squeezed vacuum dark fringe uncertainty measure effective efficiency inverse
n8932  phase sensitive amplification squeezing undo rotated squeezing interferometer vacuum return probability bandwidth resonator echo homodyne anti squeezing nonlinear imaging
n8933  symmetry restrictions Gaussian maps phase space covariant quantum channels positive on restricted domain transformations gauge classification Gaussian cone affine oscillator covariance
n8934  optical gate set tomography squeezed phase space displacement covariant transformations coherent-state probes gate set gauge freedom calibration efficiency
n8935  squeezed vacuum single mode squeezing interferometer SU(1,1) inversion second amplifier loss vacuum output overlap parity dark signal derivative second derivative phase uncertainty estimation
n8936  site:arxiv.org single mode SU(1,1) interferometer phase estimation vacuum detection time reversal squeezed vacuum single mode loss photon number no click dark fringe balanced amplifiers
n8937  site:arxiv.org SU(1,1) interferometer vacuum projection phase-sensitive amplification phase sensitivity loss single-mode squeezing reversal pump shift vacuum fringe
n8938  site:arxiv.org calibration detector efficiency squeezed vacuum rate degenerate parametric amplifier SU(1,1) phase shift coherent vacuum detection sensitivity time reversed output
n8939  site:arxiv.org controlled reversible parametric amplification squeezing echo trapped ion reverse squeezing same amplifier phase rotation vacuum detector probability tomography
n8940  site:arxiv.org Gaussian process tomography assumptions Gaussianity symplectic covariance channels noise complete characterization coherent probes Q function X matrix additive covariance noise composition
~~~
