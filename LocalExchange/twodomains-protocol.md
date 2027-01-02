# 71D · Does local commutation preserve the domain of the scale operator?

1 January 2027 UTC · [Source daaf2d01](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/daaf2d0102815d19d08b5dffd742521a53ac0a7e) · [Plan](../RESEARCH_PLAN.md)

## Hypothesis to break

Take bounded local apparatus algebras and their finite products, with the spacelike form locality of [71A](onemeter.md). Does this force the operators to preserve the **minimal** closed scale S of [71C](quietalgebra.md)? Try the zero flag of [71B](onebit.md) with log variance four. Ask separately whether a nonnegative self-adjoint **extension** compatible with every apparatus operation still exists.

## Prior work

* [Decomposition of Families of Unbounded Operators, Strasbourg seminar 22 (1975), Definition II.4, Lemma II.5 and §VI](https://www.numdam.org/item/RCP25_1975__22__A2_0.pdf#page=7) treats induced regular extensions and applications to Wightman representations. [Bagarello, Inoue and Trapani, Definition section and reduction results](https://arxiv.org/pdf/1207.2021#page=2), [Annali di Matematica (2012)](https://doi.org/10.1007/s10231-010-0183-9), distinguish a bounded weak commutant from domain invariance. The present problem asks for simultaneous compatibility for one positive central polynomial with many local apparatus operators.
* [Ibort, Lledó and Pérez-Pardo, Theorem 4.2](https://arxiv.org/pdf/1402.5537#page=10), [AHP](https://doi.org/10.1007/s00023-014-0379-4), relate invariant closed forms to invariant self-adjoint operators. This applies once we construct a nonnegative form on the enlarged domain. [Berg, §2](https://doi.org/10.1007/s40065-025-00554-8), published, discusses the competing nonnegative Jacobi extensions. The [earlier polynomial test](onebit-protocol.md) gives the zero evaluation construction.
* Searches below followed the earlier weak-commutant and later operator references. Some older OCR and index access are incomplete. No priority assertion. The field step to check is positivity on mixed apparatus vectors using a distant square, without presuming a sharp operator for that square.

## Before calculation

For normalized monomials at log variance four use row sums and extremal generalized eigenvalues. Check the norm lower bound for minimal multiplication and the failure of approximating the evaluation vector in graph norm. Compare two finite Jacobi boundary choices, one with a zero node. They should agree in moments through order $2n-2$ for n nodes, while only one carries weight at zero. Use high precision moment reconstruction plus an independent Gram ratio, target $10^{-20}$ relative agreement at n=2,3,4, held-out 6. Include a broken last moment check.

A deliberately engineered binary flag test contrasts a zero-node sampler with an all-positive sampler. Allow calibrated false-hit and miss probabilities each at most .04, retain all trials. Require exact binomial risks below .001 at 40 or more flags in 80 independent launches, and simulate two batch sizes with five-error tolerance plus one count, seed 71004. This tests discrete sampler programming only. There is no claim that a bounded experimental reading can resolve an exact zero of an unknown continuous law.

## Search log

~~~text
"weak commutant" "strong commutant" O*-algebra induced extended domain Inoue unbounded symmetric operator extension products reducing von Neumann algebra
"weak commutant" unbounded *-representations maximal invariant domain commuting von Neumann algebra symmetric operator extension Schmudgen
"weak commutant" "polynomial" "moment" projection extremal Hamburger unbounded representation evaluation at zero
"weak commutation" "von Neumann algebra" affiliated self-adjoint extension symmetric operators generated invariant domain O*Algebra positivity Friedrichs
site:arxiv.org "weak commutant" induced reduced unbounded operator algebras math Antoine Trapani Inoue
"weak commutant" "Wightman" local projections unbounded operator algebras self adjoint extension positive operators central element Friedrichs extension
"projection" "weak commutant" Wightman polynomial algebras "weak commutant" vacuum breakdown local quantization field triviality
"decomposition of families of unbounded operators" weak commutant domain extension Wightman algebra
site:arxiv.org "indeterminate" "mass at zero" self adjoint extensions Jacobi polynomial Hamburger evaluation kernel Friedrichs Krein domain
site:arxiv.org "unbounded operators" "symmetries" commuting unitary operators invariance Friedrichs extension positive domain proof
site:arxiv.org "weak commutant" reduction spectral projection Wightman local algebras 2026
"Self-adjoint extensions" "symmetries" Friedrichs extension group action Ibort theorem invariant
site:arxiv.org "Friedrichs extension" "unitary" "invariant" symmetry selfadjoint boundary invariant theorem von Neumann
site:arxiv.org "weak commutant" algebra extension representation domain weak commutants decompose unbounded operators cyclic representation
"Induced and reduced unbounded operator algebras" published DOI Inoue
"Indeterminate Stieltjes moment problems revisited" Krein Friedrichs extension zero support spectra extremal DOI 2025
~~~
