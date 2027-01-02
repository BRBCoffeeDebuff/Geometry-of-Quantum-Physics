# 71M · How simple can a stable comparison of space and time be?

1 January 2027 UTC · [Source 660bc045](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/660bc0452c3ea21b6d47842e34eafa3cfc8274c1) · [Plan](../RESEARCH_PLAN.md)

## Narrow target and prior work

Replace [the pair construction](onewindow.md) by one radial spatial density proportional to the remaining distance to a sphere raised to an integer power. Use its one-coordinate projection as the temporal density. Ask for the first nonnegative integer giving a strictly negative derivative in squared frequency. Obtain a numerical lower bound useful for a calibrated bandwidth and a failure for a smaller integer.

* [Schaback, Adv. Comput. Math. 34 (2011)](https://doi.org/10.1007/s10444-009-9142-7), [§3 around (12)](https://num.math.uni-goettingen.de/~schaback/research/papers/TMWF.pdf#page=6), cites Askey [1] for strict Fourier positivity of the truncated powers at integer exponent at least $\lfloor d/2\rfloor+1$. Equation (11) records dimension walks. The cubic in five dimensions is a known example. See also [the instructional derivation (9.38)–(9.39)](https://num.math.uni-goettingen.de/schaback/teaching/AV_2.pdf#page=198) and refs. therein.
* [Grafakos and Teschl, JFAA, Theorem 1.1](https://doi.org/10.1007/s00041-012-9242-5) relates the transform in dimension five to the negative radial derivative divided by frequency in dimension three. This already supplies the sign for the cubic. [Text](https://arxiv.org/pdf/1112.5469#page=1). See [71L](onewindow-protocol.md) for wave mean precedents.
* Searched earlier radial powers, later kernel literature, wave means and numerical particle methods. These are established weights and dimension identities. No claim to priority for an application or an inequality. Target a short self-contained proof with constants, a matched calibration and an explicit alias. Citation coverage is partial.

## Before simulation

Compare exponents 0, 1, 2 and 3. Require a broken plane-wave pair for the quadratic. Check the cubic by direct quadrature in the ball and on the clock versus its Fourier formula at 0, .1, 1, 3, 4, 8 and held-out 20, 80. Compare coarse and fine nodes with $10^{-9}$ absolute accuracy required on the fine grid. Check the squared-frequency derivative and the norm bound on a periodic superposition using independent masks. Drop the bandwidth restriction. Seed 71013.

One primary calibrated test. At a crest, $kR=3$, compare $\omega T=3$ to $\sqrt{10}$, where $T=R/c$. Use the conservative target $-H'(s)\ge .01$ up to squared frequency 20. Reject equal frequency for a time-minus-space mean below −.005. Use 1,600 independent programmed launches, Gaussian RMS .04 and total calibrated bias at most .001, including clock, phase, mask, gain, losses and aliasing. Require both conditional errors below .001. Verify speed and wavelength independently and retain every shot. Classical wave and free quantum mean satisfy the same equality. A driven pattern or dispersion may break it. Extra numerical diagnostics are controls only.

## Search log

~~~text
Askey truncated power positive definite Fourier transform dimension d=5 (1-r)^3 Wendland lower bound transform decay Askey theorem
"truncated power" "Askey" "strictly positive" Fourier transform (1-r) Wendland positive definite theorem 5 dimensions
site:arxiv.org Askey Wendland dimension walks Fourier transform positivity (1-r)^3 exact Fourier transforms dimension 5 lower bound
site:arxiv.org Wendland Askey two sided bounds odd dimensions Fourier transform strictly positive Hubbert Whittle Matern
site:arxiv.org dimension walk Fourier transform Askey scaling dimension derivative decreasing compactly supported radial Fourier transform
Askey wendland Fourier positive function cubic trig inequality sin x cos x x^2 positivity Gasper 5 dimension
"wave equation" "Wendland" mean value property single radius temporal spatial averages characterization PDE
"wave equation" Asgeirsson compact support space time averages converse Fourier fixed radius positive kernel
site:arxiv.org spatial temporal "mean value" wave equation positive definite one radius characterization wave cone compact supported
"wave equation" stability residual "single radius" mean values Fourier transform radial space time mollifier wave equation
Askey radial function Wendland original Schoenberg strictly positive transform lower bound Wu Buhmann survey later Fourier estimates
site:arxiv.org "Askey" "Fourier transform" lower bound truncated powers dimension odd Wendland spectral density hypergeometric
"The missing Wendland functions" Schaback DOI theorem 3 equation Askey Fourier transform Wendland
site:arxiv.org Askey "Wendland" Fourier transforms lower bounds 5 positive definiteness 1995 2018 Hangelbroek
site:arxiv.org "Wendland" "dimension walks" Askey positivity Buhmann compactly supported kernel Fourier spectral density
site:arxiv.org "The missing Wendland functions" Askey function radial positive definite generalized power Gneiting dimension
positive definite Wendland Fourier transform lower bounds (1-r)^3 truncated power exact transform explicit constants odd dimensions R^5 Askey
~~~
