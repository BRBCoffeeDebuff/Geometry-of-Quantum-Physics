# 62L · How much energy can one lasting mark cost?

31 December 2026 UTC · [Source fab4fe09](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fab4fe094380ba607354725e2c4230a331b77f02) · [Plan](../RESEARCH_PLAN.md)

## Question and screen

Give the bit in [62K](marker.md) a positive gap $D$ and use a perfect flip on bond $m$. The ready subspace sees a discrete well of width $m$ relative to the far side. Find the largest $D/J$ allowing a one with probability tending to unity for a pulse at site zero. Check whether a band straddling the initial energy suffices. Separate threshold resonance, a true bound state and a finite reflected pulse.

* [Longhi and Della Valle, text below Eq. 1, p. 3](https://arxiv.org/pdf/1306.0658#page=3) state the known single-particle surface criterion $|V|>1$ in hopping units. This already answers the spectral question at $m=1$. [Ito and Jensen, Eqs. 2.3 and 2.7, Definition 3.2](https://arxiv.org/pdf/1612.01329#page=4) give the half-line threshold Green function and classification. [Iantchenko and Korotyaev, spectral description after the finite support assumption in §1](https://arxiv.org/pdf/1004.2664#page=3) discuss periodic Jacobi backgrounds. Below we prove the needed constant-tail special case directly. These are arXiv versions. Boundary clocks and spin sensitivity are also addressed in [the 62K screen](marker-protocol.md).
* The discrete well problem and the sine spectrum are standard spectral theory. Our comparison is the distance dependence, wrong inference from energy overlap alone, and the probability of reading the bit, including at equality. The selective search did not settle precedence for this packaging. No originality claim.

## Fixed comparisons

Use hopping as energy unit. Test positions 1, 3 and 6 with half, equal, double and four times the first critical gap, plus $D/J=1.5$ at site 1 and a several-level well. Use direct propagation with the bit explicit at time 60, a distinct scalar computation, finite tail refinement, and compare the count of isolated energies stable below the band against the quadratic form. Allow $10^{-8}$ in probabilities and use strict thresholds away from known equality. Check the one-site critical scaling analytically. Treat finite-window readings as finite predictions.

At time 60 compare the one-site critical and 1.5 cases and the three-site half and double cases. Use 10,000 independent launches each, sampling tolerance 0.025, separate absolute systematic budget 0.005 per reading. Reject only a discrepancy above 0.030 for the specified calibrated static system. Compare a compensated step as a broken control. A standard coherent line with the same potential is the comparator.

## Search log

~~~text
discrete Schrodinger half line square well threshold critical depth tight binding surface bound state 2 cos pi 2N+1 zero energy half line
site:arxiv.org surface impurity tight binding semi infinite chain critical bound state survival probability long time band edge threshold hopping defect potential
site:arxiv.org half-line discrete Schrodinger operators threshold eigenvalues resonance Ito Jensen Jacobi Birman Schwinger Green function min
site:arxiv.org tight binding semi infinite chain square potential well threshold bound states finite number sites critical depth discrete Schrodinger equation
site:arxiv.org Feynman computer cursor output energy penalty clock potential step Hamiltonian local computation register nondegenerate hopping trapped states
site:arxiv.org Jacobi half line compactly supported potential spectral measure absolutely continuous band resonance finitely supported threshold 2026
site:arxiv.org "tight-binding" "impurity" "semi-infinite" single particle threshold surface bound state survival decay quantum walk 2026
site:arxiv.org one particle surface Tamm state "impurity" half line semi-infinite chain surface bound state criterion Hubbard energy Longhi
site:arxiv.org discrete Schrödinger operators Jacobi half line free finitely supported potentials Jost polynomials spectral measure formula scattering 2025
site:arxiv.org Feynman Kitaev "clock" tridiagonal Hamiltonian arbitrary endpoint potentials discrete Laplacian eigenvalues path boundary cos idle
~~~
