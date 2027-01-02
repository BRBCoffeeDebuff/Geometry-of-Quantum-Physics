# 71B · Can one bounded yes or no observation replace meter calibration?

31 December 2026 UTC · [Source 58ac3efe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/58ac3efe6a520ffee3b121dac3712c694b015218) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

In the polynomial theory of [70W](onecenter.md), suppose one translated localized effect and its products obey [71A](onemeter.md) locality on this same space. No meter moments. Test whether different large-distance average hit rates in the normalized vector states $X\Omega$ and $V\Omega/\sqrt{m_2}$ force the [70Z criterion](sharpcriterion.md). X is a real compact unit-variance smear. Avoid comparing just the vacuum and an excitation, which might distinguish only an atom at zero.

* [Driessler and Summers, HPA (1986), pp. 331–332](https://www.e-periodica.ch/cntmng?pid=hpa-001%3A1986%3A59%3A%3A1439#page=2) discuss the obstruction to pure phase decompositions of polynomial field algebras. [Fewster and Verch, §3](https://doi.org/10.1007/s00220-020-03800-6) give a conventional setting for induced effects.
* [Berg and Szwarc, (28) and following](https://arxiv.org/pdf/2301.00586#page=13), [published DOI](https://doi.org/10.7900/jot.2023ian02.2404), give the entire-function Hilbert space. Compare [Inverse of infinite Hankel moment matrices, pp. 2–3](https://arxiv.org/pdf/1801.06013#page=2), [SIGMA (2018)](https://doi.org/10.3842/SIGMA.2018.109), and the [weighted ideal theorem](sharpcriterion-protocol.md). [J. Approx. Theory (2011), introduction and §2](https://arxiv.org/pdf/1102.2723#page=1), [DOI](https://doi.org/10.1016/j.jat.2011.05.002), studies deleting mass at zero in Stieltjes problems. The zero exception needs an explicit test.
* Searched weakly reducing projections, Jacobi operators, moment determinacy, polynomial ideals and later field literature. Access to older literature uneven. The particular argument to try is to compare closures of successively higher powers on particle sectors. No priority claim.

## Before calculation

Can a spectral projection of the limiting effect split an indeterminate moment space into two visible sectors? Check the codimensions of nested spaces of multiples of increasing powers of v, using both even and odd particle sectors. Try a zero-only projection as a counterexample. Independently check the linear algebra with a compressed positive coordinate projection in a finite discrete gain model, and verify analytic forms of a zero evaluation direction in the lognormal Gram matrix. Require projection identities to $10^{-9}$ and a detectable defect above .01 for a nonreducing compression.

Analogue comparing **externally prepared** gain ensembles, without a nonlocal switch or postselection. Start with gains squared $10/11$ and 10 with probabilities .99 and .01. Draw with probabilities tilted by v in arm 1 and by $v^2$ in arm 2. Real unit Gaussian quadratures scaled by the gain, hit inside [−1,1]. Reject equal rates if arm 1 minus arm 2 exceeds .10 for 5,000 independent launches per arm, .01 bounded absolute bias per arm including losses. Require both Hoeffding bounds below .001. Independently calibrate the two input laws, phase, loss and threshold. Two simulation sizes, five-standard-error criterion and seed 71002. No point of a quadrature grid counts as a trial. The comparison does not prepare arbitrary sectors of the real vacuum.

## Search log

~~~text
"weak commutant" indeterminate Jacobi operator reducible symmetric unbounded moment problem spectral projections weak commutativity
"weak commutant" Hamburger moment problem strong commutation polynomial self-adjoint normal extensions pure state moment N-extremal
"weak commutant" "irreducible" powers "polynomials" symmetric operators operator algebras maximal symmetric extension projection weakly reducing subspace
"weak commutation" unbounded operators "Hankel" forms orthogonal projections polynomial subspace self-adjoint Jacobi moment problem
"weak commutant" pure states unbounded field operators extremal decomposition polynomial Borchers algebra weak irreducibility Wightman projections
"invariant subspaces" "index of determinacy" polynomials derivative kernels indeterminate Hankel moments reducing subspaces powers x Berg Duran
site:arxiv.org "indeterminate" moment derivative kernel zero vectors N extremal distribution mass zero orthogonal polynomials projection codimension Szwarc
site:arxiv.org "indeterminate" "Taylor coefficients" orthogonal polynomials entire functions kernel derivative Berg Szwarc
site:arxiv.org "indeterminate" "polynomial ideals" density index of determinacy closed subspace jets Taylor derivative polynomial
site:arxiv.org scale generalized free fields "POVM" meter bounded effects spacelike localization clustering sectors central projections irreducible
"bounded" "weak commutant" O*-algebras members preserve polynomial domain spectral projections projection weak commutant multiplication
"moment problem" "weak commutant" non commutative algebra unbounded operators decomposable projections Szafraniec Schmudgen
"Hamburger moment problem" "mass" "zero" maximum evaluation at zero Berg Krein N extremal orthogonal polynomials rho0 Stieltjes
site:arxiv.org "index of determinacy" "maximal mass" evaluation at zero N-extremal Szwarc Jacobi orthogonal polynomials Chihara
site:arxiv.org "indeterminate" "entire" reproducing kernel Hamburger moment problem Taylor coefficients all derivatives q Berg orthogonal polynomials N extremal 2026
site:arxiv.org "weak commutant" unbounded representation "von Neumann algebra" Inoue operators induced reduced algebra
"polynomial algebra" "extremal decomposition" vacuum borchers unbounded weak commutant pure phases 1986 2025
~~~
