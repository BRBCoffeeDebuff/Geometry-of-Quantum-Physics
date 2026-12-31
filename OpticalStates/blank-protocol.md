# 38C · Can the deadline minimum itself give the chance of a blank record?

29 December 2026 UTC · [Source 051e38e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/051e38eb8eb4a01768cfc9db174adce7b7162d12) · [Maximum early score](earliest-proof.md) · [Physical test pair](partner.md)

## Proposal

Use the calibrated single real traveling channel of [33K](../ActionScale/overlap-proof.md). In units of $\hbar$ let the proposed probability of a blank through time zero on a coherent input be $\alpha\exp[-\lambda E_c(Pq)]$, with $0<\alpha\le1$ the vacuum blank, $\lambda>0$ a fixed efficiency and $E_c$ the least continuation cost of 38A. Can this be the coherent diagonal of **one** two-outcome quantum measurement? Include background, loss, scale symmetry, and explicit removal of each premise. Compare one measurement for all inputs with a device chosen separately for each known pair.

## Literature checkpoint

* [Conformal net reconstruction, pp. 38–39](https://arxiv.org/pdf/1512.01995#page=39) explicitly uses uniqueness of the invariant vacuum under interval-preserving dilations (its GL96, Cor. B.2) and ergodicity of the modular group (GL96, Prop. 1.1). [Photon localization, Corollaries 18–19](https://arxiv.org/pdf/2610.30473#page=29) describes the no-vacuum-response obstruction in bounded regions. [Local quantum measurement inequality, Eq. 13](https://arxiv.org/pdf/2601.10354#page=2) treats nonzero background and coherent signals. Take the operator-algebraic result as established. Derive its implication using only coherent diagonals and dilation of this specified channel. Our half-line and one fixed effect are important.
* [33K and sources](../ActionScale/overlap-protocol.md) identifies the optimal overlap for a **known pair**, not a universal blank event. [Optical detector tomography, Eq. 1](https://arxiv.org/pdf/2102.09712#page=7) describes probabilities from measurement effects and the restrictions of phase-insensitive probes. [Four coherent states, Eqs. 24–25](https://arxiv.org/pdf/quant-ph/0702022#page=8) give exactly the two sign-randomized ensembles at a quarter turn, with a different discrimination objective. Treat the ensembles, their finite span and ordinary trace-norm discrimination as prior work.
* Searches spanned vacuum separation, modular fixed points, Weyl displacements, Gaussian effects, experimental detector tomography and later relativistic bounds. Locations refer to arXiv versions. Some related references accessible only through summaries. No priority claim. Residual issue is the **specific law at this deadline** and a robust finite-data test with measured vacuum response, independent of any inference to all dilations.

## Frozen comparison and controls

1. Check the law for a single measurement on all coherent inputs in the standard Fock representation. Ask whether any nonconstant causal scale-invariant coherent diagonal is possible. Treat calibrated optical units as an input. Remove scale invariance, causality, a common instrument and the assumed conversion to a probability. Include the vacuum response and cases of no contrast. State what is and is not ruled out by ordinary quantum mechanics.
2. Finite test at cutoff 0. In the real $q$ coordinate use a unit future direction $g(t)=(\sqrt\pi w)^{-1/2}t^{-1/2}e^{-(\log t)^2/(2w^2)}$ for $t>0$, zero otherwise, in fixed time units. Independently prepare the two equal sign mixtures of $\sqrt\mu g$ and $\sqrt\mu Jg$. Use $\mu=.15$, $w=2$, $c=.5$, $\lambda=1$, nominal vacuum blank .999 and conservative vacuum blank at least .998. Primary contrast is blank on the first mixture minus blank on the second. Upper-bound that contrast under **every** fixed quantum effect with this background. Check zero background, a narrower $w=1$, $c=.95$, loss, a phase-insensitive detector and a deliberately setting-dependent control. Retain any failure. Compare against a direct finite Fock matrix calculation, refine photon cutoff separately from time or spectral quadrature. Target $10^{-9}$ on exact numerical identities.
3. If the finite predictions separate, use a fixed midpoint with systematic allowance .002 in the difference per hypothesis. Reserve .002 risk for independent vacuum calibration, .008 for the one primary direction. Report launches per mixture with random signs, logs including misses and a sensitivity budget for waveform synthesis, clock alignment, phase errors, loss and background. Secondary controls have no separate discovery role. A conflict rejects the proposed blank law under the assumptions. It does not derive new physics.

## Search ledger

~~~text
n9491  half line dilation invariant local observable trivial vacuum Weyl algebra chiral conformal field local algebra modular centralizer modular automorphism fixed point ergodic Reeh Schlieder
n9492  localization photon detector effect vacuum dark counts bounds early localized coherent state detection fidelity one-dimensional field outcome no signaling vacuum click
n9493  Husimi symbol effects Gaussian quantum measurement no click exponential of quadratic quadratures boundedness Fock coherent probes phase insensitive vacuum dark counts noise tomography witness
n9494  homodyne detection Gaussian POVM squeezed state Q function no-click operator quadratic coherent displacement unsqueezed Gaussian Husimi norm infinitely many modes
n9495  site:arxiv.org 'centralizer' 'dilations' vacuum trivial local algebra modular flow conformal field theory wedge fixed point algebra ergodicity Reeh Schlieder
n9496  site:arxiv.org dilation subgroup vacuum invariant vector only invariant observable chiral conformal net half-line modular ergodic local factor mixing
n9497  site:arxiv.org detector POVM coherent state tomography Husimi Q functions coherent projectors informationally complete phase dependent Fourier measurement matrix element bounds detector tomography nonclassical
n9498  site:arxiv.org phase sensitive detector tomography coherence matrix diagonal off diagonal coherent states Fourier sampling estimation phase dependent POVM no click Gaussian state
n9499  site:arxiv.org localized photons causal black-box detector future dark count inequality coherent state discrimination measurement 2025 2026 Reeh Schlieder Haag
n9500  site:arxiv.org Shale criterion squeezed Gaussian POVM quantum field infinite dimensional measurement vacuum Hilbert Schmidt instrument coherent state measurement kernels heterodyne
n9501  site:arxiv.org local Weyl free massless current standard subspaces real half line modular dilation cyclic separating vacuum chiral current
n9502  site:arxiv.org 'ergodic' 'dilations' vacuum scalar 'separating' conformal net half line modular flow fixed point centralizer local algebra identity conformal nets
n9503  site:arxiv.org 'vacuum centralizer' trivial wedge vacuum local algebra modular operator ergodic centralizer Buchholz conformal field theory 2025 2026 modular dilations
n9504  site:arxiv.org coherent states fixed quantum effect covariant dilation invariant local quantum observable Reeh Schlieder theorem AQFT no click bounded times ratio vacuum
n9505  site:arxiv.org BB84 phase randomized mod 4 coherent states distinguish two bases x y quadrature basis distinguishability phase encoding coherent state quantum detection trace distance optical coherent state quartet
~~~
