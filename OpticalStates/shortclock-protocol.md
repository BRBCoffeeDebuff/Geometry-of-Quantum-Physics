# 52T · Can a shorter common turn trade clarity for more trials?

30 December 2026 UTC · [Source 20fbf28](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/20fbf28d14d49679792b1f0b5b573fa8a11ed4b7) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the same population $w$ and half-width .1 as in [52S](clockwindow.md). Allow only **one** common turn, $L=2\pi$. Compare two alternatives on the joint relative and common-phase bright bit. First allow a known positive ceiling on the absolute response outside the interval while keeping the centered response one. Second, randomly reverse some reported signs at zero common duration to enforce a nonpositive exterior with reduced contrast. Assess both against the best possible short-duration scaling. The purpose is to challenge the five-turn claim when its hypotheses are relaxed. Standard coherent control predicts the signed mean by averaging the phase, and the pair reference has unit centered response before any random reversal. The classical relative fundamental wave still averages to zero score.

## Prior art and boundaries

* The continuous line-source limit of the Dolph–Chebyshev construction is established antenna theory. [Van der Maas (1954)](https://doi.org/10.1063/1.1721495) and [the comparison in Fig. 1a, p. 1](https://www.arlassociates.net/Jul1971ArraySumApertureEff.pdf#page=1) include the concentrated edge weights. The latter and indexed excerpts were accessible. [Lynch's window discussion](https://maths.ucd.ie/~plynch/Publications/Dolph.pdf) treats sampled data. [Lin and Tong, Lemma 2](https://arxiv.org/pdf/1910.14596), [published](https://doi.org/10.22331/q-2020-11-11-361), concerns polynomial quantum filters.
* The classical Bernstein inequality, e.g. [after Eq. 30](https://arxiv.org/pdf/1802.04672#page=10), [journal](https://doi.org/10.1109/TSP.2019.2904027), bounds all real-axis derivatives of bounded entire functions of exponential type. [Tikhonov and Yuditskii](https://arxiv.org/abs/1809.09726) give a related sharp Remez theorem on the circle. [Cinque after Eq. 2.4](https://arxiv.org/pdf/2202.01904#page=3) gives the telegraph representation with even flips. [Logan](clockwindow-protocol.md) assumes a positive law and zero exterior upper bound. None of those ingredients is claimed new.
* Distinguish a minimax **absolute** response from a maximum **positive** response. Establish any residual one-sided optimum only if independently justified. This is a selective search, with no claim of priority.

## Checks and decision

Compare the analytic law against a two-state generator, Bessel density quadrature and a stochastic sampler using seed 5220. Hold out dimensionless frequency 120.25 and the edges of several windows. Require $10^{-9}$ absolute agreement for deterministic values. Try omitting the fixed maximum turn, fixing that turn alone and using a discrete grid. Compare a predeclared budget of 100,000 launches with independently calibrated total probability bias .0005 for each hypothetical apparatus, power target .9, size .025 plus .025 for calibration. These are design comparisons. One implementation would have to be chosen before a trial.

## Queries

~~~text
1 Logan extremal sign change eventually nonpositive bandlimited function non positive definite signed measure total variation cosine transform minimum norm rectangular cutoff
2 site:arxiv.org last sign change functions Fourier negative part transform positive constant one-dimensional Cohn Goncalves sign uncertainty bandlimited norm logarithmic Logan
3 site:arxiv.org eventually nonpositive bandlimited functions Logan signed measures Fourier transform negative part norm sharp
4 site:arxiv.org quasi probability simulation bandlimited spectral filter expectation one-sided lower bound quantum eigenstate fidelity cutoff time signed Hadamard test cost
5 site:arxiv.org positive weight optimal spectral filter signed cosine squared sinc window extremal probability lower bound Fourier l1 norm quantum energy spectral function
6 site:arxiv.org bandlimited linear programming majorant minorant indicator interval optimal L1 coefficients dual compact Fourier support mathematical approximation Fourier minorant
7 site:arxiv.org continuous time Dolph Chebyshev window sidelobe minimax impulse Bessel distribution cos sqrt filter Kaiser optimal spectral concentration
8 site:arxiv.org telegraph process even number Poisson changes cosh sqrt characteristic function modified Bessel density conditional even flips motion
9 site:arxiv.org one-sided Chebyshev window minimax stopband positive sidelobe signed values linear phase array factor bound peak positive side lobe
10 site:arxiv.org minimax positive definite characteristic function on ray infimum sup positive sidelobe entire band limited signed Fourier negative part extremal function
11 site:arxiv.org quantum spectroscopy randomized time maximally flat sidelobe suppression window optimal phase estimation filters resource cosine transformations 2026
12 continuous aperture Dolph Chebyshev optimum cutoff current distribution impulse modified Bessel Carleton Ksienski line source sin sqrt window
13 continuous time Dolph Chebyshev window cos sqrt continuous Dolph Lynch filter optimal window Chebyshev best bandlimited entire function minimax
14 site:arxiv.org "Chebyshev" "continuous" Dolph window line source impulse distribution cos sqrt Kraus Kaiser transform signal processing
15 site:arxiv.org spectral filtering Chebyshev polynomials optimal quantum eigenstate filters Lin Tong minimax filtering stopping time
16 site:arxiv.org positive definite function extremal minimum maximum characteristic function supremum positive over complement ball cosine transference Beurling Selberg sidelobes minimax
17 entire functions extremal achieving cos sqrt gap 'cosh' Akhiezer Remez functions exponential type Remez inequality real line cos sqrt x2 gap
18 site:arxiv.org Remez inequality entire functions exponential type sharp cosh gap measure on real line Akhiezer Chebyshev
19 site:arxiv.org Bernstein inequality bounded entire functions exponential type derivative Remez inequality cosh sqrt
20 van der Maas minimum beamwidth pattern continuous line-source Dolph Chebyshev limiting current distribution DOI
21 "Bernstein's inequality" "entire functions" exponential type derivative sup norm entire functions real line Boas proof
22 "van der Maas" Dolph Tchebycheff continuous line source 1954 antenna doi beamwidth arrays original
23 site:arxiv.org "Bernstein's inequality" "exponential type" real axis sup norm derivative bounded entire functions constant
~~~
