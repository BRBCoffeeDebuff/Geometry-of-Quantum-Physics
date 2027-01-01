# 80Q · With full preparation knowledge, how far must an arrow move to pass every later sign test?

1 January 2027 UTC · [Source 85045ac6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/85045ac6d7a73728de9625b4dd60a434feacb97c) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior work

Start at [80P](rim.md) and change the test. The incoming direction is prepared by the cosine law about a pure direction $s$. The first answer is the hemisphere sign at $a$. The intervention may know $s$ and use private coins but must be over before an arbitrary independent last axis $b$ is specified. Require the exact joint probabilities at every $s,a,b$. Seek the least uniform upper bound on angular displacement, up to probability-zero events within each preparation. No requirement of smooth dynamics or of a finite message alphabet.

* [Ruebeck, Lillystone and Emerson, Quantum 4 (2020)](https://doi.org/10.22331/q-2020-03-16-242), [§4.1.1, Eq. (16)](https://arxiv.org/pdf/1812.08218#page=6), give the independent cosine redraw. [80K](mandatory.md) forced this for a single kernel ignorant of $s$. Here the incoming label is available. [32F](../Receivers/hemisphere-proof.md) established uniqueness of each pure sign distribution by hemisphere inversion, including singular measures. [Montina's time-correlated alternative](https://doi.org/10.1103/PhysRevLett.108.160501) counts a different resource.
* [Pharr, Jakob and Humphreys, Physically Based Rendering, 4th edition (2023), §A.5.3](https://pbr-book.org/4ed/Sampling_Algorithms/Sampling_Multidimensional_Functions) presents Malley's disk method for the cosine hemisphere. [Quas and Soo, Annals of Probability](https://doi.org/10.1214/14-AOP968), [preprint p. 7 just above Remark 3](https://arxiv.org/pdf/1311.6070#page=7), recall the monotone quantile coupling for two ordered scalar distributions. These are established tools. Neither requires an instrument or the particular restricted input distribution here.
* Searched later qubit simulations, ontological updates, classical disturbance, spherical transport, stochastic domination, cosine-weighted radiometry and projected solid angle sampling. Access was limited to indexed results, open papers and the linked sources. The exact worst displacement for these conditional sphere laws was not located. No priority claim.

## Before computation

Compare the projector law $P(y,z)=(1+y\,s\cdot a)(1+yz\,a\cdot b)/4$ and the independent redraw. The full second table fixes a target disk. Examine the rare branch as $s$ approaches the direction opposite its reported pole, without conditioning on a zero-probability event. Test whether a one-dimensional ordering of required angles on the disk gives both a necessary bound and an attainable coupling for all nonzero branches. If the upper construction fails, retain only what is proved. Separate a natural coupling keeping one component fixed from a true minimum of the largest displacement.

Independently solve finite bottleneck assignments from dot products on increasing grids for the limiting law, with tolerance 2° on the finest grid. Check the cut by direct disk integration and the proposed coupling by vector sampling. Seed 80017, at least 180,000 conditional draws per case, probability tolerance .006 at several last axes, cap tolerance $10^{-7}$ radian. Hold out 137° and 179° separations. Check equality, impossible branches, rotation of axes, sign symmetry and a deliberately deflected second distribution. Record the first-branch probability separately. An admissible coupling strictly improving the bound for all inputs or an error in any exact conditional table refutes the conclusion. The continuum statement by itself is not a finite experimental protocol.

## Search log

~~~text
"Kochen-Specker model" qubit state update "disturbance" minimum angular movement ontic state Wasserstein transport conditional pure preparation
"Kochen Specker model" qubit sequential measurements measurement invasiveness distance hidden variables rotated angle rank one projective updates hemisphere Markov models minimum
site:arxiv.org "Kochen-Specker model" "state update" ontological model sequential measurement 2026 minimal distance model qubit conditional knowledge measurement
site:arxiv.org classical simulation measurement qubit hidden variable preparation disturbance optimal transport on sphere hemisphere posterior ontic distance single qubit cosine
site:arxiv.org optimal transport spherical lens two hemisphere intersection cosine law projected area density W infinity geodesic transport sphere quantile
site:arxiv.org infinity Wasserstein on sphere measures hemisphere spherical caps distance bottleneck transport stochastic domination criterion Strassen Hall
site:arxiv.org hidden variable qubit geometric invasiveness angular bound classical simulation post measurement state epistemic Kochen-Specker minimum movement hidden state Montina 2025 2026
site:arxiv.org "ontological models" "Wasserstein" quantum state update measurement pure quantum density optimal transport
site:arxiv.org "Kochen-Specker" qubit angular model "disturbance" sequential preparation ontological states measurement dependence projective rank one measurement 2026
site:arxiv.org spherical geometry sampling clipped cosine weighted hemisphere projection disk intersection two hemispheres projected solid angle cosine lune graphics sampling
site:arxiv.org "optimal transport" "hemispheres" measures sphere minimal maximum geodesic distance spherical optimal coupling explicit map
site:arxiv.org Monte Carlo graphics sampling projected hemisphere visible normals cosine distribution slice lune sphere azimuth distribution rendering
site:arxiv.org Wasserstein infinity optimal transport measure bottleneck matching sphere Strassen theorem compact coupling support deterministic map existence spherical angle cost
site:arxiv.org optimal transport sphere cap disjoint negative mass distance cosine Lambertian truncated hemisphere W∞ geodesic upper bound
Strassen stochastic dominance quantile coupling theorem vector increasing one dimensional stochastic order quantile iff "Theorem 1.A.1" Shaked Shanthikumar
W infinity coupling cost projected normal sphere theorem "cosine-weighted" hemisphere disk sampling visible spherical lune cosine density truncated cap Lambert's law
site:arxiv.org "cosine-weighted" "hemisphere" spherical ellipse projected sampling cosine Lambertian visible solid angle orthographic projection disk sampling
site:arxiv.org "hemisphere" "qubit" Kochen Specker epistemic model Lüders update independent ontic state measurement 2026 quantum stochastic kernel
site:arxiv.org infinity optimal transport spherical distance explicit bound quantile monotone spherical projection 1-Wasserstein rotated hemisphere
"Kochen-Specker" ontological measurement "optimal transport" sequential measurements qubit sign residual angle geometry optimal transport Lüders update simulation
site:arxiv.org "ontic state" "qubit" "measurement invasiveness" 2026 2025 post-measurement transitions rank one models independent Montina Wolf
"Cosine" "hemisphere" sampling projected area ellipsoid intersection hemisphere truncated cosine distribution graphics analytic sampling Lambertian
site:arxiv.org Kochen Specker ontological inverse sphere hemispherical transform Rubin inversion odd measures sign spherical harmonics hemisphere injective
site:arxiv.org Strassen theorem monotone couplings quantile stochastic order real line quantile functions inverse theorem coupling 2025
site:arxiv.org conditional coupling lift probability measures disintegration Wasserstein gluing lemma metric compact theorem Borel kernel
~~~
