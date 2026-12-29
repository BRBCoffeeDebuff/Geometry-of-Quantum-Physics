# 38E · What if the pulse energy is limited too?

29 December 2026 UTC · [Source 5b929cd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5b929cd4cd13e0b07bf05b376869183e1f38376c) · [Template noise](filters.md) · [Earlier field bound](../Fields/quiet.md)

## Claim before calculation

For a unit action template $u$ supported in a time window of length $L$ in the real causal coordinate, constrain $L$ times the mean physical angular frequency of the incident pulse $u$. Bound the overlap of its quarter turn with **any** normalized real second shape in the window. Use that bound for the fixed binary law of [38D](filters-proof.md). Determine the leading logarithmic energy cost at small allowed vacuum response and test sharpness even when both templates obey the cap. Seek a direct Fourier derivation. Earlier work on the cost of a *created excitation* must be distinguished from a cap on the incident label.

## Literature checkpoint and overlap

* [26G, §§1–4](../Fields/quiet-proof.md) and its [sources](../Fields/quiet-protocol.md) obtain a two-term result for local chiral current smears with one extra power of physical frequency in the one-particle norm. A clock interval for a current smear is not the interval for a half-integrated label. That note already explains the leading logarithm and the mechanism of rapid oscillation at the center. Do not claim that mechanism or leading coefficient as new. The exact norms, energy calibration, admissible inputs and binary readout require comparison.
* [Alaifari, Pierce and Steinerberger, published 2016](https://doi.org/10.4171/RMI/880), [Theorem 2.2](https://arxiv.org/pdf/1311.6845#page=7), [Rüland, Prop. 1.1](https://arxiv.org/pdf/1708.04285#page=2), [García-Ferrero and Rüland, Theorem 1.2](https://arxiv.org/pdf/2003.06402#page=3) give quantitative bounds on a truncated Hilbert transform. The versions checked use derivative or $H^1$ control and other observation geometries. Here the observation covers the **whole complement**, and the physical cost is the homogeneous half-derivative squared of the zero extension. The latter two are cited by preprint version.
* [Casini and Huerta, published 2009](https://doi.org/10.1088/0264-9381/26/18/185005), [Eqs. 34–39](https://arxiv.org/pdf/0903.5284#page=6), give the interval spectrum and coordinate in a fermion problem. [Braunstein and Wang, preprint Prop. 1, Eq. 5](https://arxiv.org/pdf/2609.27830#page=3) express the full generator as energy minus a positive special conformal term. Compare [Longo, Cor. 2.11 and Thm. 3.2](https://arxiv.org/pdf/2409.14408#page=10). Take the conformal bound and the interval spectrum as known. The desired result should follow by a short specialization if the domains and the passage from mean generator to squared overlap work. No change of particle statistics is proposed.
* Followed references backward to the transform spectrum and forward to treatments of quantitative uniqueness, modular energy and localized noise. Searches include late preprints. Index coverage, citation search and access are incomplete. No priority claim. The useful difference here is an explicit calibration on the first incoming template even with the companion left unrestricted in energy.

## Frozen comparison

1. Test a finite estimate and the leading exponential rate, no asymptotics used as a finite rejection criterion. Check arbitrary real profiles, endpoints, dilation, removal of either constraint and the full-mode counter. Compare with the covered Gaussian gate of 38D and with 26G. Separate energy of a hypothetical unit pulse from detector work. Try smooth real pairs with matched carriers in logit time, comparing fixed width to width decreasing like the inverse fourth root of the carrier.
2. Primary analytic pulse $u=\sqrt{30}\,t(1-t)$ on the unit interval, zero elsewhere. Test the physical energy, the projected quarter turn and a centered generator identity independently by transformations in clock time and logit time. Resolve frequency range separately from integration order. Use $10^{-8}$ for exact order-one identities. Change length and carrier. Work in logarithms when leakage becomes small and preserve any broken controls.
3. Prospective test of the **conditional** bound at dimensionless cap 2.5 on the first pulse and sensitivity at least .97. Allow .001 absolute downward systematic error in the nonblank probability. Give the number of independent vacuum launches for zero nonblanks at one-sided .01. Include missing data, false alarms, sample feasibility and the calibration of unobserved tails. If this primarily tests the assumed response law, say so. No other setting used for rejection.

## Search ledger

~~~text
n9522  finite Hilbert transform stability lower bound exterior norm truncated Hilbert transform Sobolev derivative mean frequency exponential Steinerberger Alaifari logarithmic
n9523  quantitative unique continuation truncated Hilbert transform (−1,1) exterior singular values conditional stability observability fractional energy sharp exponential estimates half derivative Riesz frequency
n9524  site:arxiv.org sharp quantitative uncertainty compact support Hardy projection Hilbert transform leakage outside interval first absolute moment energy positive frequency Fourier spectrum estimate exponential optimal
n9525  site:arxiv.org local quantum field detectors vacuum energy bandwidth purity bound exponential localized modes relativistic local measurement dark counts relative entropy Bekenstein time
n9526  site:arxiv.org Hilbert transform lower bounds fractional Sobolev stability energy localization frequency mass truncated Steinerberger 2026
n9527  finite interval Hilbert transform lower bound fractional H^1/2 quantitative unique continuation energy exterior support sharp constant analytic continuation
n9528  truncated Hilbert transform uncertainty lower bounds stability optimal exponent quantitative inversion abutting touching adjacent intervals Alaifari Defrise Rüland 2026
n9529  positive frequency temporal localization energy detector clicks dark counts Bekenstein bound modular energy coherent state timelike local detection energy accuracy
n9530  mode purity localized field vacuum shape detector energy vacuum mixing high purity optimization mode compact support bandwidth quantitative bounds local modes thermal Gaussian fields
n9531  site:arxiv.org 'finite Hilbert transform' sharp lower bounds exterior leakage frequency Sobolev H^1/2 compressed logarithmic generator energy inverse exponential sharp constants truncated transform 2026
n9532  finite interval free fermion modular energy mean energy localized wave packet logit fluctuation concentration modular Hamiltonian spectral Hilbert transform time frequency entanglement entropy exponential
n9533  locality 'energy' cost purity vacuum field mode bandlimit localized detectors Cauchy transform finite interval exact lower bound positive frequencies modular operator high frequency wavepacket Slepian
n9534  site:arxiv.org sharp constants energy lower bounds truncated Hilbert transform adjacent intervals 'fractional' norms exponential inequality 2026 analytic continuation
n9535  chiral fermion modular Hamiltonian interval quasi free localization single wave function relative entropy inverse hyperbolic tangent norm covariance local state vacuum energy bound 2026 site:arxiv.org
n9536  site:arxiv.org sharp modular Bekenstein bound chiral fermion one particle Hilbert transform interval energy Longo 2026 'standard subspaces'
n9537  site:arxiv.org modular Hamiltonian chiral massless fermion single interval eigenfunctions diagonalization tanh log ratio plane wave Casini Huerta 2009 fermions
n9538  site:arxiv.org fermion entropy interval energy Hilbert transform lower bound special conformal generator finite interval fermions 2026 localization
~~~
