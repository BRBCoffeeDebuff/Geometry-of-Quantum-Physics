# 71K · Can one stationary probe replace the whole weighted ball?

1 January 2027 UTC · [Source d7c7208c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d7c7208c8cfbe3c9a011e1a5f54bebbcd8717039) · [Plan](../RESEARCH_PLAN.md)

## Claim and overlap

Can the optimal magnetic average in [71J](ballprofile.md) be measured by a normalized time window at a single point? Check exact equality for source-free waves and the minimum over all real linear spacetime smearings confined to the same double cone, calibrated on static uniform fields. A compact time window is not a frequency cut.

[Quantum Electric Field Fluctuations and Potential Scattering, PRD 91 (2015)](https://doi.org/10.1103/PhysRevD.91.125005), [Eqs. (2)–(6)](https://arxiv.org/pdf/1503.02962#page=2), already gives inverse fourth power scaling of the variance for smooth time averages, with a shape-dependent constant. [Longo et al., §4.2](https://arxiv.org/pdf/1806.04967#page=16), [published](https://doi.org/10.1007/s00023-019-00820-4), discuss Maxwell field restriction to the time axis. [Dyda, Kuznetsov and Kwaśnicki, Theorem 3](https://arxiv.org/pdf/1509.08529#page=12), [Constr. Approx. 45 (2017)](https://doi.org/10.1007/s00365-016-9336-4), give the fractional ball formula for arbitrary positive orders, including order three on the time interval. [Kirchhoff's spherical-mean formula, Ch. 5](https://www.math.ru.nl/~burtscher/lecturenotes/2021PDEnotes.pdf#page=62) already gives the wave identity. No priority claim. Screened electromagnetic sampling, time-axis fields, statistical windows and later fractional work, partly by abstracts.

## Tests fixed in advance

Normalize R and c to one. Compare the stationary time weight proportional to $(1-t^2)^{3/2}$ with direct integration of a chord-weighted ball over independent plane waves up to 25 radians including phases, propagation directions and an independent side-lobe band. Use two resolutions, require $10^{-9}$ absolute agreement at refinement. Break with a mass term and with a displaced clock. Compare the optimal variance to a gate corresponding to the cubic spatial profile. Estimate the cost of detecting a distant sign correlation, separately from profile discrimination.

One analogue test uses unit-amplitude plane waves at $kR=2$ phased to peak at the origin, with $\omega R/c=2$ vs $\sqrt{8}$. Observe the time reading minus the simultaneous spatial average. Reject equality below −.06 for 100 independent paired trials with Gaussian difference noise RMS .1 and total absolute mean bias .01. Require both Gaussian tail risks below .001. Independently calibrate phase, bandwidth, timing, positions, amplitude and common drift and retain missing trials in the bias budget. Two simulation sizes, five standard errors, seed 71011. This challenges a known dispersion mismatch. A single successful match need not determine a dispersion relation.

## Search log

~~~text
"quantum" "electric field" averaging in time vacuum fluctuations optimal sampling function minimum variance electromagnetic field Bohr Rosenfeld lower bound spatial temporal weighted average
"vacuum fluctuations" electromagnetic field time averaging sampling function electric field mean square time Lorentzian Ford point detector
site:arxiv.org "electric field" "sampling function" vacuum fluctuations compact support time average spectral density massless field variance omega cubed
site:arxiv.org "minimum variance" "vacuum fluctuations" electromagnetic field gates space time Bohr Rosenfeld optimal smearing
"optimal" "averaging" electromagnetic field "Bohr and Rosenfeld" time measurements temporal averages vacuum uncertainty limit electric magnetic QED variance
"quantum field" time axis "Maxwell" "spherical means" double cone time smeared field finite helicity point unitary equivalence test functions
site:arxiv.org time axis finite helicity field strength restriction "4.2" test functions double cone moment Lledo Longo finite energy packets
"wave equation" "Euler Poisson Darboux" weighted spatial average center trace inverse transform even radial time Kirchhoff
"fractional Laplacian" "3/2" optimal time gate measured electric field compact support noise spectrum |ω|^3 minimum energy torsion interval
site:arxiv.org fractional Laplacian arbitrary orders torsion function interval ball 3/2 weighted Jacobi Dyda hypergeometric polyharmonic
"temporal" "window" minimal variance estimation power law blue noise spectrum f^3 optimal weighting integral compact support
site:arxiv.org optimal time averaging kernel Lorentz invariant detector electromagnetic field vacuum 2026 shot noise smearing variance
"fractional laplace operator and meijer g-function" DOI Dyda 2017 volume
"optimal" "vacuum fluctuations" optimal compact support time average electromagnetic field pulse ω^3 fractional Laplacian 2026
"Bohr" "Rosenfeld" temporal averaging quantum electric field normalized test Lorentzian variance 2024 2025 Ford Wu spatial averaging detector
~~~
