# 82F · Does forgetting the temporal preparation explain noise proportional to action?

1 January 2027 UTC · [Source bdd912a3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/bdd912a328ff732791b2a5111c9fa39c895cb8b4) · [Plan](../RESEARCH_PLAN.md)

## Screen and question

Compare two long trains at one carrier frequency with the same or nearly the same total sharp input action. Within each train the time slots are independent repetitions of a preparation. Use two independent copies of each train and only the difference of their summed payments at one output. Test a bounded cosine at a frequency inversely proportional to the square root of the total. Does asymptotic agreement of this one reading force the noise law used in [82C](oneturntwice.md)? Does it constrain anything beyond the variance? Check the physical status of any equivalence assumed between different time profiles.

* The independent-sum characteristic function proof of the central limit theorem already gives the limiting contrast. For the stronger negative control see [Gavalakis and Kontoyiannis, Theorem 1.2 and discussion of total variation on p. 3](https://arxiv.org/pdf/2106.00514#page=3), [published](https://www.sciencedirect.com/science/article/pii/S0304414923002661). Maximum lattice span and finite variance matter. Two different one-shot laws can have arbitrarily similar long-sum histograms.
* [64F](hardcap.md) proves deterministic payments for a capped signal equivalent to arbitrarily fine independent descendants. [81Z](stillcurve.md) and [82B](thirdturn.md) use cumulative energy accounting. [82E](widthofastep.md) exposes the hidden weak-input sector. [82D](threefractions.md) uses the [Yu thinning identities (1)–(2)](https://arxiv.org/pdf/0810.5203#page=1), [published](https://doi.org/10.1109/TIT.2009.2032727), which give the conventional count answer by addition.
* [Beenakker and Patra, Photon shot noise, opening discussion](https://arxiv.org/pdf/cond-mat/9905024#page=1), [published](https://doi.org/10.1142/S0217984999000439), illustrates the importance of propagation and amplification in interpreting measured noise. A lossless fixed input and division into resolved slots are specific choices here.

Search covered independent sums, finite-size and discrete central limit results, optical noise, convolution powers, and related measurement work. Included accessible primary texts and indexed related reports. No priority claimed for the central limit argument or variance additivity.

## Registered comparison

Check the single calibrated contrast against variance per input action for arbitrary bounded individual readings with independent repetitions. Require an explicit finite bound and treat finite local storage separately. Remove the identification of totals and try two incommensurable action species. Try a correlated control. Compare aggregating perturbed three-unit meters from [82C](oneturntwice.md) with aggregating ordinary ones. Check whether even total variation vanishes.

For a finite diagnostic, at $p=(3-\sqrt5)/2$ compare total 128 reference units as 128 single-unit or 64 double-unit pulses. Use reference scale 0.25 in the cosine. Test one two-unit piece per double pulse against two independent unit pieces. Allow absolute systematic error 0.01 per mean and require 1% size and 1% miss by a bounded test of independent pairs of trains. Hold out other lengths. Use direct convolution and an independent complex transform, tolerance $10^{-10}$. Simulate from individual counts with a fixed seed. Report whether the comparison is a physical derivation of the noise premise or an operational restatement.

## Search log

~~~text
site:arxiv.org "convergence in total variation" discrete local limit theorem iid lattice sums maximal span relative entropy binomial central limit
site:arxiv.org total variation sums independent random variables equivalent variance discrete gaussian iid local central limit discrete entropic
site:arxiv.org central limit theorem pairs of random sums asymptotic indistinguishability statistics identical moments approximate sums gaussian lattice
site:arxiv.org identifiability distributions from independent repeated sums central limit theorem statistical experiments detecting cumulants aggregated data matching moments
site:arxiv.org "shot noise" arbitrary source beam splitter number eigenstates independent optical time bins additive variance equal mean splitting optical pulse
site:arxiv.org photon statistics finite photon number distribution attenuation beam splitter multimode Fock states number detector total photon law temporal modes
site:arxiv.org photon statistics shot noise equal splitting homogeneous independent increments bounded support infinitely divisible distributions variance deterministic
site:arxiv.org "bounded support" infinitely divisible random variable degenerate variance n divisible
site:arxiv.org "independent" energy "beam splitter" aggregate shot noise photon flux Fano factor quantization variance particle charge power spectral density
site:arxiv.org quantum "central limit theorem" fluctuation spin macroscopic observables coarse graining independent copies distinction first two moments gaussian measurement optical
site:arxiv.org "approximate" additive function on positive semigroup additive continuity Diophantine near multiples Cauchy equation
site:arxiv.org "aggregation" "binomial" convolution kernel thinning characterization number observations shot noise family sums
"Entropy and the discrete central limit theorem" Gavalakis Kontoyiannis theorem discrete relative entropy lattice spacing
site:arxiv.org "discrete central limit theorem" total variation relative entropy span discretised Gaussian Gavalakis
site:arxiv.org "local central limit theorem" lattice variables Gnedenko maximal span iid Szewczak Weber
site:arxiv.org "total variation" "local limit theorem" integer valued random variables discrete normal distribution sums lattice central limit 2025 2026
site:arxiv.org statistical estimation moments "aggregated data" inference convolution powers higher cumulants many samples
site:arxiv.org "macroscopic" "central limit" indistinguishable gaussian resolution many body fluctuation observables first two moments references
site:arxiv.org "photon shot noise" wave particle independent photodiode beam splitter statistics Beenakker quantum optical
site:arxiv.org "multimode" "binomial" "loss" number resolving detector thinning Fock photon counting total number
site:arxiv.org "characteristic function" "beam splitter" counts independent coherent states difference photocounts homodyne shot noise partitioning optical modes
site:arxiv.org aggregate observation sums random variables inference moments Central limit theorem noise statistical identifiability higher cumulants sample complexity total variation iid convolutions
site:arxiv.org "discrete entropic central limit" paper local limit theorem relative entropy rates binomial 2026
site:arxiv.org "Fano factor" "effective charge" noise heterogeneous Poisson variance additive shot noise frequency scales
~~~
