# 62X · When can two different detector frequencies give the same final spin?

31 December 2026 UTC · [Source 4bfb3b87](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4bfb3b87fa86d1484655ef11f50a1d53cd2f6cd5) · [Plan](../RESEARCH_PLAN.md)

## Originality checkpoint

In [62W](disk.md) the rotating-frame projection obeys the classical Grushin disk speed limit even with hidden quantum degrees of freedom. Ask for the smallest length from a rim point to a given angular direction, with final radius free. Apply it to two known frequencies at one observation time with the same initial transverse spin and an unknown norm-bounded transverse interaction under each hypothesis. Determine when full final states can coincide. Restrict the first calculation to a nominal angular difference at most $\pi$ and address wrapping separately. No claim about use of the same calibrated disturbance on both devices, multipulse estimation or intermediate probes.

* **Treat geodesics and their turning points as prior.** [Bonnard et al., ESAIM COCV 17 (2011), §3.3.1 and Proposition 3.2](https://numdam.org/item/10.1051/cocv/2010004.pdf#page=13), [DOI](https://doi.org/10.1051/cocv/2010004), explicitly integrate extremals leaving the equator. We will verify the parametrization by differentiation to avoid angle branch and time normalization issues. [Boscain et al., Eqs. 30–31 and Proposition 8](https://arxiv.org/pdf/2010.09368#page=29) give the time interpretation. [62W](disk-protocol.md) credits the disk coordinates. [41O §2](../OpticalStates/detour-proof.md#2-the-cost-of-reaching-the-complement) uses a related speed constraint for amplitudes in a fermion problem.
* [Optimal control for discrimination, Fig. 1](https://arxiv.org/pdf/2007.09729#page=4) addresses gain from applied controls. We seek worst-case **overlap** under potentially different unknown interactions. The frequency threshold and same-state witnesses are the comparisons to check. Public preprint and journal texts, no exhaustive priority determination.

## Design

At frequencies 0.25 and 1.25, norm ceiling 1, compare times 1/8, 0.3, the first nonzero contact of the two possible sets, 0.5, 1 and a full relative turn. Include the boundary where a pole becomes accessible, and a larger gap difference with wraparound. Test with explicit scalar fields fed to a separate two-component Schrödinger solver. Cross-check a variational lower bound by quadrature, refine time steps separately, compare endpoints and all three spin components to $10^{-8}$. Use a constant-field control and a longitudinal term deliberately outside the class. Compare a one-axis test with a calibrated full tomography for equality. Give a conservative sample-size calculation at 0.3 if discrimination is possible, signed bias 0.003 and one-sided risk 0.001. No optimization over data.

## Search log

~~~text
"Grushin" sphere "equator" length distance arclength geodesic "first return" angle azimuth Boscain conjugate locus
site:arxiv.org Grushin sphere "equator" "geodesic" length longitude distance optimal control Bloch
"Grushin sphere" explicit geodesics "period" time angle equator optimal quantum transfer minimal path longitude target meridian
time optimal motion spin equator to equator sub Riemannian sphere phase gate horizontal control qubit geodesic length formula pi Boscain minimal time
site:arxiv.org frequency discrimination transverse control robustness adversarial unknown Hamiltonian minimum time two frequencies identical qubit state robust phase masking distinguishability 2026
site:arxiv.org geodesic horizontal SU(2) exact distance fibre phase gate "pi" sub Riemannian Boscain Rossi shortest
~~~
