# 53L · How expensive is a large deflection with the switch fixed at one instant?

30 December 2026 UTC · [Source d4a72c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d4a72c676becf1b42276147ed34bcc2c59aa068a) · [Plan](../RESEARCH_PLAN.md)

## Proposed comparison

Use the [53K passing pulse](closedmixer-proof.md) with uniform weight over a control period $2\pi$ and a unit path column $x(\theta)$ fixed to $e_1$ at zero and hence at the final instant. Price **this column history** by the dimensionless harmonic filling $E=\sum_{n\ne0}|n|\|x_n\|^2$ with normalized boundary measure. This is an additional use of the disk functional from [51D](halfprice-proof.md). It is not the energy or absolute action of the optical carrier. For a fixed observed redirected fraction at least $p\in(0,1)$ ask if the price stays positive. If not, constrain mean square angular speed to $B^2$. Seek the sharp leading and logarithmic corrections as $B$ grows, and a lower estimate valid at finite speed. Test whether an arc or a chord controls the answer. A singular jump is disallowed. No use of hidden outcome labels.

Conventional coherent optics and one-excitation quantum optics both give the average $1-|x_1|^2$ under ideal detection. Neither makes this cost a universal bound. The question is whether a proposed mathematical measure of time variation could protect the observed routing. Input distribution, duration, output gating and which function is being filled must remain explicit.

## Prior results

* [Brasco, Gómez-Castro and Vázquez, Lemma 5.1](https://arxiv.org/pdf/2007.08000#page=17), [published](https://doi.org/10.1007/s00526-021-01934-6), give the critical logarithmic cutoffs. [37X](gated-proof.md) already uses the failure of point control. A vanishing price with no bandwidth restriction alone is an application.
* [Bartuccelli, Deane and Zelik](https://doi.org/10.1017/S0308210511000473), [§4, Lemma 4.1 and discussion of the double logarithm](https://arxiv.org/pdf/1012.2061#page=15), and [Ilyin and Zelik, Thm. 2.8](https://arxiv.org/pdf/1303.0957), manuscript version, develop critical interpolation and extremal Green functions for scalar point constraints. [Dao and Nguyen, Thm. 1.5](https://arxiv.org/pdf/1805.06672#page=2), [published](https://doi.org/10.1016/j.crma.2018.05.009), cover fractional criticality. No new claim for this method.
* [Ignat and Moser, Thm. 2](https://arxiv.org/pdf/1501.07542#page=6), [published](https://doi.org/10.1007/s00205-016-0964-4), and [follow-up, Thm. 1](https://arxiv.org/pdf/2007.05327#page=4) study logarithmic energies for Néel walls. Their nonlocal term acts on one component, with prescribed wall data. Here the nonlocal price sees the whole unit vector, with mean output constraint and a hard speed budget. Compare [sphere-valued fractional maps](https://doi.org/10.1007/s00205-014-0776-3). Selective reference and citation search, no priority claim.

## Planned checks

Use a smooth real two-path candidate, compare direct propagation and spectral cost, refine both Fourier truncation and integration, and include a different smooth switch that fails to become cheap. Test $p=.25,.50$ and hold out $p=.90$. Compare a finite bound against attained examples and the inverse-cost expansion against a scalar series evaluated independently, recording finite-speed discrepancies. Require deterministic agreement $10^{-9}$ for fixed finite spectra after resolving the waveform. Distinguish the asymptotic claim from a certified finite optimum. Calibrate a dimensionless example in units of a common period, with separate errors on angular speed, sheet price and redirected fraction. This is a mathematical design, with no statistical rejection counted as a new experiment.

## Queries

~~~text
1 sharp logarithmic interpolation critical H^1/2 circle endpoint capacity energy bounded H^1 best constant periodic Brezis Gallouet Wainger Sobolev optimal inequality
2 site:arxiv.org sharp logarithmic interpolation inequality fractional Sobolev functions critical torus Fourier series point evaluation sharp constants Ilyin Zelik Brezis Gallouet one dimension
3 site:arxiv.org half harmonic maps energy sphere H^1/2 capacity neck geodesic logarithmic loop minimal energy boundary trace sharp cutoff speed Ginzburg Landau
4 site:arxiv.org harmonic extension circle H^1/2 small energy sphere valued maps uniformly bounded away from zero Möbius Dirichlet normalization nearest projection
5 site:arxiv.org energy fractional half harmonic maps S1 point constraint capacity boundary sphere logarithmic divergent small energy geodesic target
6 site:arxiv.org sharp Sobolev interpolation H 1/2 H1 logarithmic inequality zero mean one dimensional periodic functions critical evaluation Green function
7 site:arxiv.org optimized sharp logarithmic Sobolev interpolation Brezis Gallouet Ilyin Bartuccelli Zelik torus extremal functions H^1 critical log log correction pointwise Green
8 site:arxiv.org Brezis Wainger inequality optimal double logarithmic correction sharp constant critical fractional Sobolev one-dimensional periodic Morii Sato Wadade
9 site:arxiv.org disk harmonic extension small H1/2 circle sphere energy conformal invariance Fourier Hopf maps free boundary degree near constant uniform gradient
10 site:arxiv.org 1/2 harmonic maps S1 small energy extension circle vortex degree estimate Poisson kernel distance to unit sphere conformal barycenter
11 site:arxiv.org fractional sharp Sobolev logarithmic critical interpolation one dimensional Dirichlet H^1/2 constraints |n| Green's function capacity critical Sobolev limit exact constant optimal
12 site:arxiv.org sharp half-order fractional Sobolev Brezis Wainger logarithm geodesic target manifold constraint dimension one boundary limit harmonic maps small energy 2026
13 "Asymptotic expansions and extremals" Bartuccelli Zelik critical torus DOI period Math 2013 interpolation optimal logarithmic constant Green's functions asymptotics sharp interpolation Ilyin doi
14 site:arxiv.org Sharp logarithmic estimate capacity of point for constrained manifold sphere maps harmonic energy circle boundary fractional H1/2 spin waves interpolation arcsin asymptotic
15 site:arxiv.org Néel walls micromagnetics H1/2 H1 logarithmic capacity nonlocal Dirichlet energy second order asymptotics angle harmonic extension point constraint spin
16 site:arxiv.org nonlocal exchange energy O(2) order critical fractional circle domain phase logarithmic interactions Néel walls Ignat Moser geodesic distance second order limit
17 site:arxiv.org optimal logarithmic interpolation periodic H^{1/2} Bartuccelli 1d filter asymptotics endpoint constrained circle fixed modulus minimum energy Brezis Gallouet 2026
18 "Green's function asymptotics and sharp point-wise interpolation inequalities" Zelik Ilyin DOI USPEKHI
19 "Brezis-Gallouet-Wainger type inequality with critical fractional Sobolev space" doi Dao Nguyen
20 site:arxiv.org small scale capacity inequality critical Sobolev optimal double log correction near extremizers bounded sphere fractional energy H^{1/2} control pulse switching
~~~
