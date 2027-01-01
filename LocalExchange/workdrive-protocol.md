# 71T · What happens if the knobs set energy couplings instead of phase coefficients?

1 January 2027 UTC · [Source 4b095c30](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/4b095c30e521a5e9714196259c7afcd47fe295d2) · [Plan](../RESEARCH_PLAN.md)

## Physical assumption being changed

Keep the positive-scale family in [71S](twokicks.md). Assume a laboratory can set the energy coefficients of a current and a quadratic response independently of the sector. Use the same conversion $A v$ between energy and time generator on the drive and the free field within each sector. Compare fixed-duration responses with and without a current while keeping the entire quadratic history fixed. Test arbitrary time dependence under finite-mode assumptions, then identify the continuum conditions that would be needed. Ask whether correlated control gain can defeat a conclusion.

## Prior results

* [Cariolaro and Pierobon, Theorem 1, preprint](https://arxiv.org/pdf/1704.02008#page=4), expresses Gaussian evolution as a symplectic matrix and displacement. [Nicacio and Maia, 2026 preprint, around (11)–(14)](https://arxiv.org/pdf/2609.16435#page=3), treat time-dependent quadratic work with both contributions. [Talkner et al., Phys. Rev. E (2008)](https://doi.org/10.1103/PhysRevE.78.011115), [forced oscillator and coherent state discussion, (40)–(42)](https://arxiv.org/pdf/0803.2808#page=7), handle oscillator work statistics.
* [Fewster and Verch, (4.4)–(4.6)](https://arxiv.org/pdf/1810.06512#page=20), [Commun. Math. Phys. (2020)](https://doi.org/10.1007/s00220-020-03800-6), give an explicit spacetime-local quadratic probe in scalar field theory. [Białynicki-Birula and Białynicka-Birula, Eqs. (24), (27)](https://arxiv.org/pdf/0810.0759), [Phys. Rev. A (2008)](https://doi.org/10.1103/PhysRevA.78.042109), address parametrically driven electromagnetic modes in a medium. Neither reference establishes the required two controls for an unknown sector.
* Earlier and subsequent literature on affine dynamics, work, photon creation and calibration searched. The affine decomposition is standard. The remaining target is how changing calibration weights the unobserved scales and how little knowledge of the pulse shape is needed. Partial coverage only.

## Before calculation

Compare one oscillator, initially in vacuum, in units $A=\omega=1$, at fixed 1 and a shared scale .5 or 1.5 equally. Use at least three noncommuting stages with current and a varying stiffness, once with the current disabled. Check the predicted decomposition by independent Fock exponentials at two or more cutoffs against an affine classical evolution, requiring fine error below $10^{-8}$. Keep a held-out pulse and unequal mixture, zero current, no quadratic modulation, a common mis-set current strength and a gain correlated with the sector. Identify controls that erase sensitivity.

An engineered precision target uses four means in reference units, two excesses with the current off and two increments when it is turned on. Require independent calibration of a ratio for each pair of means, including subtractions and systematic losses. Model the two *reported ratio estimates* per independent block by Gaussian noise of SD at most .25 each with arbitrary within-block correlation, absolute bias at most .02 each. Reject equal conversion if the quadratic ratio minus current ratio exceeds .125 on average in 600 independent blocks. Require both risks below .001 at the fixed and shared preparations. Seed 71020, two block counts and five standard errors. This is a required instrument precision, not a claim that a single launch gives a ratio or has Gaussian errors.

## Search log

~~~text
time dependent linear and quadratic Hamiltonian driven harmonic oscillators symplectic evolution classical displacement independent hbar excess work parametric oscillator thermal vacuum
site:arxiv.org "work" "parametric oscillator" time dependent forced harmonic oscillator frequency displacement quantum work general quadratic Hamiltonian
site:arxiv.org photon creation by classical current coherent states electromagnetic external source time dependent hbar classical radiation energy number photons
site:arxiv.org Gaussian unitaries driven quadratic Hamiltonians time dependent covariance displacement symplectic matrix Bogoliubov affine force
site:arxiv.org local spacetime smeared Wick square scalar squeezed external potential scattering finite relative entropy relative energy
site:arxiv.org quantum fields external source linear scalar time dependent mass potential unitary implementability Fewster Verch Bogoliubov energy
site:arxiv.org relative Cauchy evolution scalar external potential scattering derivative bosonic locally covariant Fewster Verch field system probe local interaction Klein Gordon
site:arxiv.org time varying permittivity Maxwell photon pair creation dynamical Casimir effect squeezed vacuum classical driving time electromagnetic radiation
site:arxiv.org Maxwell "dynamical Casimir" photon generation driving force simultaneous quadratic and linear source displacement squeezed states classical force oscillators
site:arxiv.org unknown Planck constant oscillator energy photon number calibration action scale classical coherent work noise amplifier harmonic arithmetic means
site:arxiv.org linear quadratic response "Planck constant" coherent states squeezing comparison action scale unknown quantization energy generator variation
site:arxiv.org "common gain" Gaussian squeezed displacement probe optical loss calibration nonlinear time varying coupling work high frequency pulses
"From Hamiltonians to complex symplectic transformations" DOI Cariolaro
"Quantum fields and local measurements" Fewster Verch DOI CMP example scalar coupled fields scattering
site:arxiv.org "work" "driven harmonic oscillator" Talkner energy work characteristic function forced oscillator dephasing exact formula radiation
site:arxiv.org nonautonomous system quadratic linear boson Hamiltonian phase space symplectic displacement Gaussian evolution time dependent driven Gaussian state mechanics
site:arxiv.org "classical current" "coherent state" photon creation time dependent current electromagnetic field radiation quantum coherent Fock states
"Exact Work Characteristic Functions for Time-Dependent Bosonic Quadratic Hamiltonians" citation coherent displacement simultaneous
site:arxiv.org Boson "time-dependent quadratic" force work generating functional coherent thermal drive Gaussian systems affine symplectic
~~~
