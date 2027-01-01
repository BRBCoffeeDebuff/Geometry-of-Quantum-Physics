# 72E · What is lost when a distant packet is added and removed from a measurement test?

1 January 2027 UTC · [Source f90ad487](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f90ad487bf6836a3b1f9647b0ac113a0ae657c85) · [Plan](../RESEARCH_PLAN.md)

## Minimal claim

In [72C](largerscale.md) add a translated remote normalized Wick pair or four-packet polynomial on the bra and ket of a bounded apparatus product. Identify the limit of all fixed matrix elements and of the norm of its output. Check whether convergence of the first automatically gives convergence of best packet recovery. Distinguish the distance limit for one fixed approximant from choosing trial-dependent approximants.

* [Duch and Herdegen, §§6.6–6.9](https://arxiv.org/pdf/1410.7665#page=28), [Lett. Math. Phys. (2015)](https://doi.org/10.1007/s11005-014-0733-y), treat the Fock structure of massless scattering limits with additional hypotheses. This test uses a spacelike translate of a compact polynomial in an existing free-field representation. It concerns a bounded operator **between** two such packets.
* [Choi, Johnston and Kribs, Theorem 8](https://arxiv.org/pdf/0811.0947#page=10), [J. Phys. A (2009)](https://doi.org/10.1088/1751-8113/42/24/245303), give the multiplicative-domain test by equality in Schwarz inequalities. The compression identity is standard. The [nested ideals](onebit.md) and [spatial averaging](sharpfields.md) are earlier parts of this project. See also [72D's search](doubleprobe-protocol.md) on local vectors and vacuum polarization. The target is to identify an exact compression and its lost norm from **weak product locality**, without assuming factorization or an energy cutoff. No priority claim. Several scattering references were accessible as abstracts or excerpts.

## Comparisons fixed first

Use one fixed real field X normalized at unit gain, and $:X^{2n}:/\sqrt{(2n)!}$ for $n=1,2$. Compare the vacuum average of a local cosine observable with the result between spectator packets. Keep $V=.5,1.5$ equally likely. Test correlations .6, .2, .02 and zero between the local and distant unit Gaussian quadratures before scaling. Match two-dimensional Gauss–Hermite integration against direct harmonic oscillator matrix elements and the independent infinite separation limit. Require $10^{-9}$ accuracy at the refined order. Check the held-out four-packet state. Also test an apparent norm defect from a truncated scale space, and the full-space limit.

Use the two-packet, zero-correlation preparation for a hypothetical comparison. Simulate normalized packet outcomes by sampling the induced gain weights and Gaussian meter. Seed 72005. At 2,000 and 20,000 independent readings check five standard errors plus $10^{-9}$. Compare against the unchanged-gain prediction at the midpoint of the two predicted means. Require both Hoeffding bounds below .001 at full size allowing .01 absolute mean bias. Independently calibrate gain, packet preparation and normalization, quadrature reference, correlation, loss and missed outcomes. Distinguish a prepared field vector from a deterministic remote operation.

## Search log

~~~text
bounded operators weak locality finite particle sectors asymptotic number tail translated photon local scattering Haag Ruelle compactness of particle number
massless quantum field split property Haag Swieca compactness asymptotic translations Haag Ruelle massless photons Fock number energy nuclearity
weak commutation local Wick operator coefficients shift total particle finite sector estimates locality bounded operator closability Bostelmann Cadamuro
Fock representation action local bounded observables annihilation operator bounds particle number summability spacelike remote cluster estimates
operator weak domain preserving fields translated creation annihilation generalized locality Jacobi moment kernel entire indeterminate weights inclusion bound
"massless asymptotic fields" domains massless particles Dybalski Herdegen Haag Ruelle arxiv
"Wick expansion" "quadratic forms" locality bounded operators Bostelmann Cadamuro operator expansion Fock arxiv
Stinespring compression homomorphism multiplicative domain projection Choi identity Stinespring operator algebra theorem
"multiplicative domain" unital completely positive map Choi proof projection Stinespring lemma arxiv
cluster separability scattering spectator particles local observables space translation approaches limit matrix element factorization theorem disconnected contributions
localized operator matrix elements spectator particle delta functions kinematical pole Bostelmann free fields crossed form factors disconnected
~~~
