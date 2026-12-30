# 44Z · Replace the infinite comb by a finite calibration

30 December 2026 UTC · [Source 6da9993](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6da9993d4c86a1fcf3be6f4509a514b3a27bdad4) · [Plan](../RESEARCH_PLAN.md)

## Literature and scope

[44Y](teeth-proof.md) gives exact powers for a complete perfect comb below one beat period, and a counterexample to exact inference with a finite list and excess span. Test a **finite, uniform error bound** using just incident-normalized endpoint errors. There is no derivative instrument. Keep the global passive finite-response assumption, including an independently known gap in duration below one beat. Produce one actionable error budget, a worst-case noise scaling example and a failure at the excluded edge.

* Classical Hermite sampling already reconstructs from values and derivatives. See [44Y's screen](teeth-protocol.md), [2010 J. Korean Math. Soc., pp. 1299–1316](https://koreascience.or.kr/article/JAKO201030859416641.pdf#page=1) on truncation, amplitude and jitter, and [Numerical Algorithms, (2.1) and §3](https://doi.org/10.1007/s11075-023-01535-8) for the linear canonical transform. Compare [Qian, published localization method](https://www.sciencedirect.com/science/article/pii/S1063520306000959) for Hermite multipliers. Indexed excerpts for these sources. Usual decay and known derivative samples need care with nondecaying transmission powers and absent slopes.
* [Kircheis, Potts and Tasche, Theorems 3.2 and 3.4](https://arxiv.org/pdf/2203.09973), [published](https://doi.org/10.1007/s43670-022-00039-1), and [subsequent optimization, Theorem 3.1](https://arxiv.org/pdf/2407.16401) study localized Shannon sampling and noise. Compare [recent preprint Theorem 2.5](https://arxiv.org/abs/2611.11461) on optimal rates from local samples in a bandlimited square-integrable class. No claim about optimal truncation constants. [44X](lastwave-proof.md) gives a classical slope bound near full and empty readings.
* Searched regularization, derivative sampling and approximate extrema as well as optical readout. The methods are prior. The application concerns a calibrated optical worst-case probability, lack of a measured derivative, spectral atoms and a matching order obstruction. Limited full text and no priority claim.

## Freeze before deriving or testing

1. Use $x=1/2$, three ports, duration upper bound $B=3\pi/2$, absolute bad power $e=10^{-5}$ at each integer $1-m,\dots,m$, with $m=12$ primary. Seek error below .03 on port zero against the ordinary Fourier value $4/9$. Try multiplying by a fourth power of sinc using available spectral margin, and an independent truncation or direct calculation. Include unknown unselected modes, finite pulse averaging and error in the physical time calibration.
2. Vary $m=2,4,8,12,16,32,64$, $B$ and leakage separately. Check bounds with passive cascades, common frequency offsets, a full-period device that defeats the guarantee without duration control, and independent contour or numerical reconstruction of one known waveform. Use $10^{-8}$ tolerance on resolved identities, give tail limits separately. Preserve any failure and report if a square-root dependence on bad power is necessary.
3. Contrast the short class with the specific lossless full-period device of [44Y](teeth-check.md) at the held-out half tone, .005 aggregate bias for each. Seek size and miss below .01 accounting for all 24 calibration settings and the single primary comparison. Give the cost of establishing the bound before using it. State the strongest valid null and the conventional prediction.

## Queries

~~~text
1 site:arxiv.org regularized Hermite derivative sampling localized error bandlimited oversampling first derivative samples Gaussian window truncation
2 site:arxiv.org Hermite sampling derivative truncation bounds bandlimited functions values derivatives oversampling decay error Shannon
3 site:arxiv.org regularized Shannon reconstruction compact window localized sampling Kircheis Potts error Bernstein noise
4 truncation error derivative sampling Hermite bandlimited functions grating frequency calibration
5 site:arxiv.org bandlimited signal localization regularization sampling Hermite derivatives exponential convergence perturbation noise squared sinc window
6 derivative sampling series Hermite truncation error sampling expansions oversampled functions sinc Gaussian signals bound derivatives Jagerman
7 site:arxiv.org bandlimited functions oversampling localization derivative samples sine type exponential convergence finite samples
8 "Hermite" "sampling" "truncation" sampling series regularized Hermite sampling expansion derivatives Gaussian localization bandlimited sinc Hermite interpolation error
9 site:arxiv.org "Hermite sampling" oversampling derivatives reconstructions regularized Hermite sampling formula reconstruction truncation
10 site:arxiv.org bandlimited reconstruction 1-bit samples amplitude extrema Hermite interpolation derivative near maximum Bernstein
11 "ERROR ANALYSIS ASSOCIATED WITH UNIFORM HERMITE" Hermite interpolation equation truncation bound author 2010 47 theorem
12 "Localization operator based on sampling multipliers" Hermite multipliers theorem exponential accuracy DOI sampling 2007
13 "Hermite" "truncation error" sampling Asharabi Hermite regularized Shannon 2022 Hermite-Gauss sampling approximation
~~~
