# 88L · What is the exact best average-rate calibration after n half-turn visits?

2 January 2027 UTC · [Source 08fa2c30](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/08fa2c30a78c799596600da386f36ecc53f1042c) · [Plan](../RESEARCH_PLAN.md)

## Claim and chosen scope

Keep the [88K](twodrifts.md)  affinely encoded difference $\theta=\pi(p-x)$, with $x$ uniform and hidden, $p$ arbitrary. Each device use has two relative phase values $1,e^{i\theta}$ up to a common phase. Permit arbitrary known mixing, auxiliary paths and standard binary measurement, with at most $n$ occupied uses. No extra access to either register. Determine the least possible worst absolute difference between the unconditional first-port rate and $p$. Fix $\pi$ here because the possible differences then cover the entire phase circle once. The one-use optimum of 88K already warns that this is not in general the best scale. Contrast varying $p$ with drawing one hidden launch repeatedly.

## Prior and gap

* [Bustamante, Quesada and Martínez-Cruz, abstract](https://doi.org/10.1016/j.jat.2012.02.006), JAT 164 (2012), 791–802, obtain best one-sided approximants to discontinuous sign and Heaviside functions by Hermite interpolation at Jacobi zeros. Here the sign error changes orientation between half-circles. The continuous target after transformation and the lower bound on the polynomial as well as the upper bound matter. Only the abstract was checked for this article.
* [Cohn and Kumar, §2.1, Lemma 2.1](https://arxiv.org/pdf/math/0607446#page=11), [JAMS](https://doi.org/10.1090/S0894-0347-06-00546-7), use the classical Hermite remainder in constructing a polynomial bound. [NIST DLMF §3.5(v)](https://dlmf.nist.gov/3.5#v) covers Gauss quadrature. [Dong et al., abstract](https://arxiv.org/pdf/2608.30937), preprint, use constrained uniform approximation for quantum signal processing. Here the objective is an integral, with a hard probability constraint at every angle. Include the [88J phase synthesis](zzthin-protocol.md) and [88I query bounds](zzsilent-protocol.md) as prior.
* Public searches in extremal sine series, one-sided approximation, optical discrimination, phase estimation, positive interpolation, numerical integration and later quantum filters. Some tangential or empty. No priority inference for the approximation tools or query model. Investigate the exact minimax bias and whether the optimizing response can really be implemented.

## Registered comparisons

Compare a Gauss–Legendre bound and a constructed response, the [88F sine-window strategy](zzpasses.md) and a direct discretized constrained linear optimization for small degrees. Check $n=1,2,3,4,5,7,15,31$ or more, preserving even degrees. Test all phases for the probability condition analytically. Numerically require bounds and independent integration within $10^{-8}$, the small-degree grid optimization within $10^{-4}$ and synthesized settings within $10^{-6}$. Include held-out $p=.01,.25,.7,.99$ and a broken response that violates the probability cap. No claim of improving the conventional quantum prediction. Give a test on fresh launches with independently measured phase settings.

## Search log

~~~text
best L1 approximation sign function trigonometric polynomial bounded by one odd half circle Chebyshev Gauss Legendre quadrature extremal odd harmonics
max integral odd sine polynomial bounded in absolute value by one semicircle L1 extremal Legendre quadrature Hermite interpolation minorant
site:arxiv.org "sign function" approximation "bounded" trigonometric polynomials Vaaler best L1 one sided bounded constrained approximation
site:arxiv.org bounded quantum phase discrimination sign semicircle unknown phase average success optimal quantum queries phase shift unitary 2026
single qubit quantum signal processing optimal sign approximation average probability classification Haar uniform phase shifted half circle threshold polynomial
site:arxiv.org "one-sided" approximation "Hermite interpolation" Gaussian quadrature best L1 minorant absolutely monotonic derivatives Legendre nodes
best polynomial minorant inverse square root "Hermite" quadrature Legendre truncated power positive bounded approximation [-1,1]
site:arxiv.org optimal quantum signal processing polynomial average sign threshold Legendre phase filter quantum classification Chebyshev L1 minimax
extremal sine polynomial L1 bounded sup norm maximize integral sine polynomial 1-sin x polynomial quadrature Szego Fejer
site:arxiv.org best polynomial approximation "sign" bounded constrained average absolute error QSP approximation sign function one-sided polynomial Ganea Vaaler
bounded trigonometric approximation square wave maximum integral half period filter design least absolute error no overshoot classical extremal polynomial
site:arxiv.org binary phase estimation discrimination angle on semicircle eigenphase query minimax error half circle unknown phase postselection phase discrimination average risk
"Extremum problems for non-negative sine polynomials" extremal integrals Fejer maximum
"one-sided" polynomial approximation "absolutely monotonic" Hermite interpolation Gauss Jacobi quadrature minimal integral minorant polynomials extremal Bojanov
site:arxiv.org sharp bounds polynomial minorants Gaussian quadrature interpolation sphere positive absolutely monotone Hermite Cohn Kumar Yudin
"one-sided" "Gauss" best polynomial L1 approximation functions with positive derivatives Markov Stieltjes quadrature Hermite interpolation Brass Petras
site:arxiv.org sharp lower bound quadrature error integral gauss legendre inverse square root endpoint singularities asymptotic Sidi Verlinden
"Best one-sided L1 approximation to the Heaviside and sign functions" DOI hypotheses
"sign function" approximation "no overshoot" entire bandlimited extremal Beurling constrained bounded odd polynomials
site:arxiv.org Vaaler approximation sign bandlimited function bounded by 1 extremal bounded odd L1 error
site:arxiv.org Bayesian phase estimation optimal measurement function even cost arbitrary polynomials query complexity phase unitary error classification 2026
site:arxiv.org uniform phase threshold "quantum signal processing" "Legendre" positive polynomial sign extremal approximation bounded response
Hermite interpolation "Legendre" nodes best weighted one sided approximation Hermite-Fejer positive (1-x^2)^(-1/2) polynomials
site:arxiv.org positive Hermite interpolation polynomial at Gauss Legendre nodes Fejer basis convergence positivity Lagrange square
"integral of a sine polynomial" extremum bounded absolute value one quadrature best approximation integral half 0 π signum
site:dlmf.nist.gov Gauss Legendre quadrature integration nodes exact weights 3.5 Legendre
site:arxiv.org minimax "sign" "integrated" quantum signal processing 2026 approximation L1 distribution
site:arxiv.org difference "quantum phase estimation" discriminator unitary single parameter quantum query trigonometric polynomial normalized all algorithms Laneve 2026
site:arxiv.org one-sided approximation interpolation absolutely monotone functions Gaussian quadrature optimality linear programming bounds Cohn Kumar 2026
~~~
