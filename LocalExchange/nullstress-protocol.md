# 71R · Can the vacuum subtraction be identified with a gravitational source?

1 January 2027 UTC · [Source 03324b2c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/03324b2cf84a2cd80787e35a43adfb26ab458ad7) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Take [71P](vacuumzero.md) at finite resolution, extend the same spatial filter to Maxwell stress and compare scalar and central subtraction. Ask whether the residual tensor could be a covariant change of the vacuum energy. Require a unitary Lorentz action on a positive Hilbert space with an invariant state for the covariant comparison. Do not require every translation-invariant state vector to be individually Lorentz invariant. Separate a mean-field equation from a measurement of fluctuations.

* [Koksma and Prokopec, preprint (2011), (6)–(7)](https://arxiv.org/pdf/1105.6296#page=1) and [Bilić, Domazet and Guberina, pp. 2–3, refs. 18–19](https://arxiv.org/pdf/1110.2393#page=2), [Phys. Lett. B](https://doi.org/10.1016/j.physletb.2011.12.025), explain why a three-momentum cutoff can give radiation pressure and why the renormalized result need not share that equation of state.
* [Hollands and Wald, Theorem 5.1](https://arxiv.org/pdf/gr-qc/0103074#page=31), [Commun. Math. Phys.](https://doi.org/10.1007/s002200100540), restrict the ambiguity of local covariant Wick powers under further axioms in a scalar theory. We do not transfer that classification to non-scalar centers.
* [Padmanabhan, (12) and discussion](https://arxiv.org/pdf/gr-qc/0609012#page=10), [Int. J. Mod. Phys. D](https://doi.org/10.1142/S0218271806009455), uses null-vector variations insensitive to metric shifts. [Jacobson, (22)–(25)](https://arxiv.org/pdf/1505.04753#page=4), [Phys. Rev. Lett.](https://doi.org/10.1103/PhysRevLett.116.201101), exhibits the undetermined constant in a geometric entanglement argument. [Hu and Verdaguer, (1.6)–(1.7)](https://arxiv.org/pdf/gr-qc/0211090#page=5), [Class. Quantum Grav.](https://doi.org/10.1088/0264-9381/20/6/201), distinguish a source expectation from stress noise.
* Searches included covariance, later regularization work, null probes, reducible vacua and stochastic gravity. This is a check of compatibility using standard tensor geometry. The remaining detail concerns a translation-invariant **component of a vacuum vector**, allowing degeneracy. No claim of exhaustive coverage or priority.

## Before simulation

Check pressure by direct averages of plane-wave electric and magnetic components. Refine angular cubature and random directions separately. Compare with a Lorentz-invariant constant, a frame-dependent radiation background and a directed flow. Use six signed axes and the three normalized sums of axis pairs to check the null-contraction kernel. Delete one direction. Check an additional held-out direction and a boost with Doppler factor two. Require analytic and matrix/mode results within $10^{-10}$ on the fine grid, sampled components within five standard errors plus $10^{-10}$, seed 71018.

A single analogue control uses an isotropic wave ensemble of unit energy density. A projection on a specified null vector with time component one has a known reading of zero for a pure metric contribution. Reject this tensor template above .6 averaged over 500 independent single-direction draws. Require both risks below .001 under an absolute mean calibration bias of .05, with independent angular, stress, energy and loss calibration. Count all attempts. The comparator is a synthesized tensor. A laboratory light beam does not create a freely adjustable cosmological constant.

## Search log

~~~text
site:arxiv.org cosmological constant vacuum stress sharp momentum cutoff w=1/3 Lorentz invariance momentum cutoff renormalization zero point energy radiation
site:arxiv.org Maxwell field vacuum equation of state stress tensor 1/3 Lorentz invariant regularization zero point cosmological constant
site:arxiv.org stress renormalization Maxwell free field locally covariant conserved geometric ambiguity Wald axioms counterterms metric conformal trace anomaly Minkowski vacuum
site:arxiv.org quantum fields curved spacetime ambiguity renormalization conserved tensors Wald cosmological constant flat vacuum stress tensor Wick polynomial local covariance
site:arxiv.org stochastic gravity noise kernel subtraction state independent stress energy tensor connected fluctuations cosmological constant metric Minkowski vacuum
site:arxiv.org quantum gravity semiclassical Einstein equations superselection sector mixture vacuum energy density cosmological constant expectation values stress fluctuations
site:arxiv.org vacuum energy shift Einstein equations stress energy renormalization cosmological constant vacuum ambiguity central superselection
site:arxiv.org superselection sectors cosmological constant observable central charges different values universe gravity stress
site:arxiv.org holography entanglement equilibrium energy null stress contraction cosmological constant vacuum energy Jacobson Einstein geometry Rindler
site:arxiv.org stress energy constant shift null vectors gravitation invariance cosmological constant Padmanabhan detector
site:arxiv.org trace anomaly electromagnetism free field locally covariant Maxwell stress energy tensor point splitting quantum electromagnetic field renormalized conservation
site:arxiv.org conformal invariant field vacuum regularization three dimensional cutoff pressure Lorentz frame zero point fluctuations electromagnetic tensor Martin Akhmedov
site:arxiv.org "cosmological constant" Lorentz invariance violation "pressure" "cutoff" radiation vacuum p = ρ/3 Koksma Prokopec Martın 2012
site:arxiv.org cosmological constant vacuum "radiation" "three-momentum" "pressure" Maggiore noncovariant counterterms radiation zero point vacuum stress tensor cutoff scalar equation of state
site:arxiv.org covariant conservation "bare" energy "equation of state" cutoff massless w 1/3 vacuum EM pressure quartic radiation FRW
site:arxiv.org zero-point "Lorentz invariance" massless photon "equation of state" spatial momentum cutoff vacuum Zel'dovich Martin
site:arxiv.org "cosmological constant" "Wald's axioms" "stress-energy" renormalization freedom vacuum constant metric stress massless Minkowski
site:arxiv.org "Lorentz invariant vacuum" "cutoff" vacuum stress tensor "radiation" non covariant terms counterterms two point function pressure cosmological constant
site:arxiv.org "finite-dimensional unitary" Lorentz group vacuum degeneracy Lorentz invariant tensors Hilbert space trivial representation noncompact
site:arxiv.org "translation-invariant" vacuum vector Wightman axioms Lorentz invariant no uniqueness invariant vectors degenerate vacua stress tensor vacuum
site:arxiv.org "finite dimensional" noncompact Lorentz group no nontrivial unitary representations boosts finite dim unitary representations light cone invariance tensor spinors
site:arxiv.org Lorentz invariance "vacuum fluctuations" cutoff Koksma Prokopec Lorentz energy equation pressure counterterms renormalization Maggiore cosmological constant
"The Cosmological Constant and Lorentz Invariance of the Vacuum State" Koksma journal DOI
site:arxiv.org "null contractions" "metric" if symmetric tensor vanishes all null vectors scalar multiple metric proof relativity
site:arxiv.org characteristic stress tensor boost lightlike null rescaling invariant vector stress energy density vacuum expectation Lorentz invariant proof positivity Minkowski
site:arxiv.org moment conditions "null vectors" symmetric tensor contraction determine up to metric light ray transform kernel Minkowski inverse problems
site:arxiv.org "stress tensor" vacuum variance invariant boost null null energy ANEC modular scaling homogeneous stress fluctuations
~~~
