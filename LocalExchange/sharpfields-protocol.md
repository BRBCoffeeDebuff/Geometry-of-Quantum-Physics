# 70Y · Does sharp locality constrain the tail of the hidden scale?

31 December 2026 UTC · [Source b459b925](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b459b925465039681eed2c1816682977ba25f374) · [Plan](../RESEARCH_PLAN.md)

## Minimal hypothesis and nearest work

Require a translation-covariant family of self-adjoint extensions of the real compact smears of [70W](onecenter.md) on the same polynomial-cyclic space, with commuting **spectral projections** at spacelike separation. Ask whether these strong readout properties force a unique scale law even when the central moments grow arbitrarily fast. This would rule out the [70X](samepowers.md) lognormal example for such sharp field extensions.

* [Driessler and Summers, Helv. Phys. Acta (1986), pp. 331–332](https://www.e-periodica.ch/cntmng?pid=hpa-001%3A1986%3A59%3A%3A1439#page=2) give the general decomposition problem. [Drago and Moretti, Theorem 23](https://arxiv.org/pdf/1903.07496#page=23), [published](https://doi.org/10.1007/s11005-020-01277-x), explain the broader class of generalized measurements.
* [Berg and Szwarc, (28) and the reproducing kernel on p. 13](https://arxiv.org/pdf/2301.00586#page=13), [J. Operator Theory](https://doi.org/10.7900/jot.2023ian02.2404), give bounded evaluation on the entire-function space for an indeterminate Hamburger problem. Derivative evaluation follows by Cauchy integration on a circle. See [follow-up II, §2](https://arxiv.org/pdf/2510.04690#page=6), [published DOI](https://doi.org/10.1007/s43036-026-00537-2). Weighted degrees of determinacy also appear in [JFA (2022), p. 10 and ref. 5, Theorem 3.6](https://arxiv.org/pdf/2105.07252#page=10), [DOI](https://doi.org/10.1016/j.jfa.2022.109674).
* The intended combination is spatial averaging of bounded observables, central conditioning, then polynomial density tested on the four-particle part of one field packet. No originality claim. Queries below span field affiliation, ergodic projections and weighted polynomial density. No exhaustive citation index, limited older full text.

## Before calculation

Check whether strong locality can put bounded functions of the scale into the same cyclic field space. Try to approximate v by $v^2p(v)$ in squared norm, p polynomial. Test a compact scale with two atoms and the indeterminate lognormal of 70X. A false numerical convergence with an ill-conditioned moment matrix must not decide the theorem. Use 100 or more decimal digits and an independent distance estimate from the kernel or a Gram determinant. Check errors below $10^{-9}$ for the compact two-atom fit, and positive residual at degrees 0, 1, 3, 7 and held-out 11 for the lognormal. Deterministic, no sampling error.

As a separate conventional wave comparator, read a bounded cosine averaged over N independent orthogonal Gaussian modes with a single squared gain .25 or 1.75. At s=1 classify by whether the average is above .47. Require both Hoeffding bounds below .001 at N=512 with separately validated bias .01 including lost scores. Compare two sizes, conditional variance to five sampling errors and 20,000 batches per gain, seed 70025. This estimates one common hidden gain, without testing infinite-dimensional sharpness.

## Search log

~~~text
"Wightman fields" "strong locality" "essentially self-adjoint" affiliation commutant locality algebraic field methods
"central decomposition" Wightman fields affiliated local algebra "vacuum states" asymptotic abelian cluster invariant vector pure phases
"strong locality" Wightman reconstruction local nets Haag duality essential self adjointness Borchers operators affiliated algebra
site:arxiv.org "local algebras" "Wightman fields" "strong commutativity" polynomial field domain linear energy bounds
site:arxiv.org "weak commutant" "Wightman" algebras field strong commutation Driessler Summers
"vacuum" "asymptotically abelian" center ergodic decomposition vacuum clustering spatial average Araki Haag Ruelle states
"vacuum sector" "Wightman" "decomposition" local operators affiliated correlation functions ground projection
"mean ergodic theorem" local algebra vacuum projection averaged translates center asymptotic abelianness cluster decomposition
site:arxiv.org observable center "ergodic decomposition" local operator central sequence spatial average algebraic QFT observable order parameter
site:arxiv.org infinitely many modes "scale mixture" Schoenberg radial symmetry homodyne quantum de finetti bosonic
site:arxiv.org "weak locality" "strong locality" Wightman affiliation exponentiation polynomial essential self adjointness self-adjoint extension
site:arxiv.org "decomposition of relativistic quantum field theories into pure phases" decomposition algebraic Driessler
"index of determinacy" "polynomials" dense L2 Christoffel indeterminate moment problem Berg Durán multiplication x^2
site:arxiv.org "indeterminate" "polynomials" "point evaluations" Hamburger derivative reproducing kernel entire functions density moments
site:arxiv.org "N-extremal" "index of determinacy" deleting mass density moments Berg Duran
"determinacy" "polynomials" dense L2(x^2+1) measure M Riesz moments operator self-adjointness
"vacuum states" "ergodic" center invariant vectors space translations Haag Borchers decomposition Ruelle
site:arxiv.org "invariant vectors" "center" "asymptotically abelian" states C algebra projection mean
site:arxiv.org "indeterminate moment problem" orthonormal polynomials bounded on compact sets complex plane kernel Berg
site:arxiv.org "spectral" "Hamburger moment problem" "N-extremal" Berg polynomials dense second derivative evaluations 2025
"Index of determinacy" ultradeterminacy Hilbert quantum field theory polynomials powers closure moment problem cyclicity
~~~
