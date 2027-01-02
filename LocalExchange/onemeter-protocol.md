# 71A · Can one noisy local probe force the sharp field criterion?

31 December 2026 UTC · [Source 871e25d4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/871e25d4fecd988608c5eee41d4730c7210506a9) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Keep the polynomial field assumptions of [70W](onecenter.md). Replace all sharp fields by one translated positive operator valued meter. Require its local bounded apparatus algebras to commute at spacelike separation and commute as forms with distant polynomial fields. Require a finite vacuum fourth moment (no assigned value) and second-moment calibration for the relevant matrix elements, allowing known additive noise. Test whether such a meter on the **same field space** implies [70Z](sharpcriterion.md). Try dropping calibration down to one measured histogram. Do not infer sharpness of the noisy meter.

## Screen

[Fewster and Verch, CMP 378 (2020)](https://doi.org/10.1007/s00220-020-03800-6), [Thm. 3.2, (3.13)–(3.14), pp. 11–12](https://arxiv.org/pdf/1810.06512#page=12), give induced observables, localization conditions and excess probe variance. [Asymptotic measurement schemes, Theorems 5.1–2](https://arxiv.org/pdf/2203.09529#page=18), [published](https://doi.org/10.1007/s00023-022-01239-0), study limits of probe couplings. [Quantum field measurements in the Fewster–Verch framework, Lett. Math. Phys. 2025, §3.1](https://doi.org/10.1007/s11005-025-02001-3) treats Gaussian modulation of scalar field measurements. These provide conventional models, without a conclusion here about the high moments of one shared unknown scale. The [70X compression issue](samepowers.md) motivates the same-space condition. Searched weak commutants, unsharp measurements, localization and later measurement schemes, using accessible texts and abstracts. No priority inference.

## Before calculation

Use spatial averages of truncated squares to obtain a bounded abelian algebra of limiting observations. Check if it captures the vector $V\Omega$, and whether this forces the whole tower $V^j\Omega$ by conditional positivity. Test whether products of the bounded apparatus, as opposed to individual effects, enter.

For an analogue, use .25 and 1.75 equally probable squared gains, unit quadratures and independent centered normal noise of variance .25. A blind generator producing independent gains for each output mimics all one-meter marginals. Use tagged independent gain challenges. With 4,000 large-gain trials, reject a blind generator below 1,310 readings inside [−.5,.5], allowing .01 absolute bias including missing scores. Require exact binomial errors below .001. Calibrate tags, excess noise, independent gain and dropout separately. Seed 71001, two sample sizes, compare analytic conditional means and interval rates to direct samples within five standard errors. Check four versus many modes per shared preparation. One binary rejection rule.

## Search log

~~~text
site:arxiv.org "weak commutant" polynomial algebra POVM GNS self adjointness moment problem locality
"weak commutant" "moment problem" symmetric operator powers strong commutation unbounded polynomial algebra irreducible extremal measure purity
"weak commutant" Wightman polynomial fields irreducible Driessler Summers unbounded operator local field algebra central decomposition affiliated
"noncommutative" "weak commutant" "POVM" moment problem selfadjoint measurability quantum field theoretic observables
site:arxiv.org POVM local measurement algebra field probe system Fewster Verch sharp weak commutation spacelike observables
site:arxiv.org "local measurement" "polynomial" algebraic QFT Fewster probe second moment noise POVM local observables
"local effects" relativistic quantum measurement unsharp observables locality local positive operator valued measure microcausality unbounded field
"weak commutant" "strong commutant" self adjointness moment problem GNS Inoue Schmudgen affiliated multiplication operator
site:arxiv.org "Hamburger" weak commutant bounded hankel forms positive measures polynomials commutation condition Szwarc
"POVM" moment Wightman algebra compression weak commutant sharp power martingale spectral locality Naimark extensibility
site:arxiv.org unsharp locality records "Fewster" induced system observables measurement scheme causality 2026 gaussian probe
site:arxiv.org "local measurements" "asymptotic" free field Gaussian smear measurement Fewster Jubb Ruep
"second moments" "POVM" sharpness two moments theorem Pietrzycki Stochel unbounded self-adjointness noise
"commutative POVM" smearing measurement sharpness moments two moments auxiliary spectral Naimark second moment self-adjointness
site:arxiv.org "asymptotic measurement schemes" local Gaussian observable quasilocal POVM sharp Fewster variance
"Quantum fields and local measurements" "Gaussian" probe asymptotic noise lower bounds 2025 subsequent effects Fewster
"weak commutant" "POVM" unbounded *-algebras polynomial field sharpness strong locality measurable observable sequential powers Lüders operation
"quantum fields and local measurements" doi Fewster Verch Commun Math Phys 2020 3.2 variance (3.13)
"two moments" "POVM" sharpness Pietrzycki Stochel operator measure selfadjoint approximation characterization unbounded arxiv
~~~
