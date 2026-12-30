# 45C · Do two equal paths fix dependence on strength as well as phase?

30 December 2026 UTC · [Source 74e9450](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/74e945047678fa5d1c30f4c384187b6dae5341e5) · [Plan](../RESEARCH_PLAN.md)

## Small claim and literature

Fix a reference and treat the complex scalar $z$ of a weak contribution as a calibrated optical input. Let $F(z)$ be its unconditional pair contrast with the reference, without assuming proportionality to $z$. Consider $|z|\le2R$. If two equal-radius contributions can be merged without changing that interaction and the separate interactions add, $F(z+w)=F(z)+F(w)$ for equal magnitudes. Can **just two families** suffice on this bounded disk? Test (i) arbitrary angles on the rim of radius $R$ and (ii) collinear equal additions up to that radius. Seek a cutoff-independent mean-square stability bound and a measurable failure of either family alone.

* The full equal-norm implication is prior work. [Ger and Sikorska (1997), (1), Theorems A and B](https://journals.us.edu.pl/index.php/AMSIL/article/download/14186/10914/40548#page=1) state the real inner product result going back to Alsina and García-Roig, ref. 1. See [Szabó (1993), §1](https://doi.org/10.5486/PMD.1993.1355) for the higher-dimensional normed setting. [Ger and Sikorska, Theorem 3, (10)–(11), pp. 95–96](https://journals.us.edu.pl/index.php/AMSIL/article/download/14186/10914/40548#page=7) obtain a uniform stability theorem using $2^{-n}f(2^n x)$ on an unbounded space. This scaling is unavailable for probabilities on a passive input disk. Checked later work on conditional Cauchy equations and [orthogonal stability](https://doi.org/10.1016/j.jmaa.2005.05.052). The indexed separation result S0362546X12002854 did not open.
* [Wright and Weigert, Theorem 1](https://doi.org/10.1007/s10701-019-00275-x) derive linearity on a finite interval with additional hypotheses and apply it to effects. [Caticha, §4 around (18)](https://arxiv.org/pdf/quant-ph/9804012#page=11), [published](https://doi.org/10.1103/PhysRevA.57.1572), treats addition in an amplitude representation. Compare [the path assumption in 45A](fourcopies-proof.md) and [the previous random test](tilts-proof.md). Our contrast can be negative and the physical premise concerns a reference-sensitive event when two inputs are merged.
* Searched functional equations and Born-rule arguments, including predecessor and later work. Limited access to some articles. The underlying equation and harmonic tools are not proposed as new. Distinguish a shorter sufficient operational test from a derivation of any microscopic law.

## Frozen comparison

1. Use $x=\cos a$, $a$ uniform on $[0,\pi]$, and uniform independent common phase. Compare the radii $R$, $2R|x|$, $R|x|$ with a reversal for negative $x$. Test the same outer arms also at opposite angles $\pm\arccos(x/2)$. Try Fourier projection in phase and Chebyshev projection in $x$. Seek an explicit error bound on the whole measured disk. Check if either family is dispensable, including a higher harmonic and a size-dependent gain.
2. Simulate an ordinary single-excitation circuit and a pair of nonstandard but probability-bounded response tables. Use $R=1/4$, reference amplitude $1/3$. Give explicit room for unused input and output, loss, a signed phase and no event. Compare blocked counts, analytic limits and separate quadrature at tolerance $10^{-8}$ for resolved identities. Include a small arm mismatch and attenuation. No postselection.
3. Reserve the aligned collinear doubling at radius $R/2$ as a primary test against an alternative passing all fixed-radius merges. Compare unconditional rates with efficiency .80, dark probability .002 and aggregate bias .005 per predicted probability, one-sided size and miss below .01. State any additional premise needed to turn this into a full single-port probability or a universal action law.

## Queries

~~~text
1 Born rule derivation amplitude additivity real Cauchy functional equation interferometer operational sums phase Caticha probabilities amplitudes continuous refinement
2 orthogonally additive functional equation equal length vectors condition norms equal Cauchy Jensen sphere orthogonally additive functions stability Banach Ratz
3 stability functional equations additive vectors of equal norm conditions conditional Cauchy functional equation equal norm vector mapping real euclidean
4 site:arxiv.org deriving Born rule by amplitude addition pairwise functional equation norm equality Gleason optical amplitude continuity
5 site:arxiv.org approximate conditional Cauchy functional equations Hyers Ulam equal norm orthogonally additive Pexiderized Jensen equation
6 site:arxiv.org Born rule phase equal superpositions two path interference relative amplitudes recombination testing consistency amplitude addition Son Han
7 additivity functional equation for vectors of equal norm characterization of additive functions normed linear space equal lengths
8 "conditional Cauchy" "equal norm" additive mappings isosceles homogeneous functional equation Sikorska
9 "on spheres" "Cauchy" conditional functional equation ||x||=||y|| additivity characterization norm space Euclidean Sikorska Ratz
10 "Cauchy equation" "equal norms" additive mapping equation equal lengths vector space norm stability
11 "conditional" "Cauchy functional equation" normed space restricted equation Rätz Ger György Szabó equal norms 2025
12 site:arxiv.org experimental interference testing complex Born rule amplitudes blocking Feynman sum rule composition path integral nonlinear detector efficiency
13 "Cauchy equation on spheres" local stability ball Gajda Ratz Ger Sikorska inequality Hyers
14 "additivity on spheres" "stability" equal norm additive mapping sphere plane 2 dimension problem Cauchy equation restricted
15 "Cauchy equation on spheres" conditional additive two-dimensional normed space Szostok
16 "Cauchy" functional equation x+y spheres same norm Ratz Garcia-Roig 1987 equation orthogonal
~~~
