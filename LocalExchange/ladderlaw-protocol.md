# 83K · How well can a finite number of ideal probes certify the entire count law?

1 January 2027 UTC · [Source 6e52c20b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6e52c20b6d8dd0017c18f3b60dfa54c34ecff95f) · [Plan](../RESEARCH_PLAN.md)

## Scope and test

Start from [83J](secondprobe.md). A phase-conjugating mean is prescribed on successive number transitions. If the first $m$ input levels beginning at vacuum each give the minimum mean, try to turn the exact transitions into binomial moment constraints on the vacuum output. Let $H_m$ be the mean output on the first level without equality, possibly only bounded above. Derive an explicit total variation bound without imposing a count cutoff. Keep the stronger all-input mean requirement when constructing counterexamples. Test how much the second probe changes if the first excited input is also known to minimize noise.

## Literature

* [Infusino, Kuna, Lebowitz and Speer, Theorems 3.1–3.2](https://arxiv.org/pdf/1504.02989#page=8), [published](https://doi.org/10.1016/j.jmaa.2017.02.060), give exact discrete moment realizability criteria. [Prékopa](https://doi.org/10.1287/opre.38.2.227), published, optimizes event probabilities from binomial moments by linear programming. [Dynes et al., Fig. 6 and discussion following Eq. (15)](https://arxiv.org/pdf/1711.00440#page=5), [published](https://doi.org/10.1364/OE.26.022733), constrain photon probabilities using correlations. These approaches start with the moments. A distribution feasible for a truncated moment program need not be a response on every quantum input.
* The squared-polynomial bound on a point mass is the classical Christoffel variational principle, e.g. [Lasserre and Pauwels, preprint Theorem 3.1 and Eq. (3.2)](https://arxiv.org/pdf/1701.02886#page=7). The geometric weights belong to the [Meixner family, DLMF Table 18.19.1](https://dlmf.nist.gov/18.19#T1), [Eq. 18.20.7](https://dlmf.nist.gov/18.20#E7). Reuse these tools. The question here is how a cap on the next **device response** modifies a count certificate and how to extend compatible laws to channels.
* [41H](../OpticalStates/burst.md) already uses size bias to bound hidden bursts of fermionic origin. [83J](secondprobe-protocol.md) and its sources include conjugation, Gaussian noise and the projection bound. Different physical models. Search by detector correlations, distribution recovery, binomial moments, weighted kernels and amplifier rigidity located no exact equivalent combination. Access included excerpts, abstracts and preprints. No priority claim.

## Comparators and checks

Compare the thermal law $2^{-k-1}$, discrete alternatives, and the naive inversion of finitely many factorial moments. Try a finite-support optimization against analytic bounds without treating its cutoff as physical. Check normalization and moments by rational arithmetic and compare with a different numerical method. Try $H_2=3,6,7.3,12$, with 7.3 held out in the original comparison. Test how many exact transitions a full-distribution guarantee of .01 would demand for a representative next mean at most twice its Gaussian value. Preserve weak bounds and failures of extrapolation. Check finite resolution and a broken equality control. Require numerical checks within $10^{-8}$ after refinement. Specify which instrument would actually estimate the observables, how often and subject to which errors. A guarantee assuming exact first moments is not a confidence interval from finite sampled means.

## Search log

~~~text
"photon number" "Meixner polynomials" bounds from factorial moments photon distribution quantum optics truncated thermal state
"Meixner" "moment problem" geometric distribution sharp tails truncated discrete moment exact probability at zero Christoffel function
"discrete truncated moment problem" nonnegative integers moment bounds given binomial moments support infinite discrete exact upper lower bounds mass
geometric distribution moment matching total variation discrete truncated moments convergence Meixner polynomials tail estimates
photon number distribution thermal state reconstruction bound factorial moments lower upper probabilities generating function finite moments quantum optics
model independent photon number distribution bounds Fock state probabilities finite factorial moments partial data photon statistics truncated moment arxiv
"thermal" "fully characterized" g(n) higher factorial moment constraints thermal-like light bounds number distributions non Gaussian pseudothermal radiation
"phase conjugation" coherent photons first moments vacuum number output minimum constraints Gaussian amplifier equality process tomography limited Fock probes
"quantum amplifier" conjugate first moments added noise rigidity vacuum factorial moments arbitrary nonlinear optical channels photocount saturation ideal gain calibration
"photon number distribution" "bounds" "higher-order" correlation functions g two g three thermal photon number populations upper bounds
site:arxiv.org "truncated moment problem" "N0" polynomials adjacent roots discrete integer inequalities
site:arxiv.org "Testing the photon-number statistics" correlation bounds Rarity truncated upper lower
site:arxiv.org "photon number distribution" model independent bounds g2 g3 factorial moments thermal light reconstruction sources higher-order correlations limits
"binomial moments" "sharp" discrete moment problem probability exactly one maximum lower bound lower limit number of events Prékopa linear program
"binomial moments" "exactly" discrete optimal probabilities Prékopa and Boros upper bounds unbounded count nonnegative integers
"infinite discrete" integer moment problem nonnegative polynomial tight upper and lower bounds probability at one discrete orthogonal moments geometric tail
"Chernoff" "Meixner" moment matching total variation distance discrete geometric distribution polynomial inequalities lower bound approximation discrete memoryless
"geometric distribution" binomial moments distance distribution moment matching analytic continuation Hardy discrete total variation upper bounds
"binomial moments" "total variation" approximation geometric distribution truncated probabilities discrete random variables
"orthogonal polynomials" "Meixner" DLMF normalization hypergeometric discrete orthogonal weight geometric Christoffel bounds
site:arxiv.org Christoffel function mass point kernel reciprocal maximum atom Christoffel Damanik Simon moments theorem
site:dlmf.nist.gov "Meixner" Orthogonality Table 18.19 constant c m
site:arxiv.org "Meixner" "geometric" orthogonality polynomials distribution normalization
site:arxiv.org "thermal" "finite" "photon-number" bounds photon distribution autocorrelation reconstruction probabilities binomial moments linear programming Dynes optimization
site:arxiv.org "photon-number" "factorial moments" mean and total variation bound thermal photon distribution higher correlation function light
site:arxiv.org "probability distribution" "total variation" matching moments moment problem integer counts discrete distributions uniform convergence factorial moments W1
truncated discrete moment matching binomial moments Meixner total variation distribution distance tail sizes exponential convergence orthogonal polynomials
"Testing the photon-number statistics" Dynes DOI correlation functions bounds paper subsequent light sources distribution
"Sharp Bounds on Probabilities Using Linear Programming" Prékopa binomial moments DOI
"moment problem" "geometric distribution" "Christoffel" measures probability generating functions bounds sharp extremal probability
~~~
