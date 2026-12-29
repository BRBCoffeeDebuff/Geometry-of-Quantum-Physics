# 34P · Where should a stationary receiver spend its reference energy?

29 December 2026 UTC · [Source e4e5b0e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e4e5b0e77e4f3d3339cee87e37d0868be1c33f19)

**Question.** Use one specified coherent pulse or its advance by one, both with unit action and unit energy in the scales of [34J](budget.md). Permit independently prepared coherent references with a known relative phase and a fixed mean energy budget. Read vacuum on chosen outputs of frequency-preserving passive linear optics, accepting the original with certainty. Which reference spectrum and coupling minimize acceptance on the shifted input? Does causality of the network spoil the frequency-by-frequency bound? Allow delays, known pulse shapes and preprogramming of the auxiliary input. No adaptation to the unknown pulse. Compare a matched copy and the unrestricted reference results. Identify any excluded resources.

## Prior results

* [Sedlák et al., Eq. 4.1 and §IV](https://arxiv.org/pdf/0706.1892#page=5) show the coherent beam splitter rule and optimal comparison for two unknown inputs. [Andersson et al. Eq. 3](https://arxiv.org/pdf/quant-ph/0601130#page=2) give the balanced difference port. [Earlier one-sided comparison](reference-proof.md) supplies the optimal projection when all number-preserving operations are available. [34O](energyref-proof.md) changes the conserved quantity. Use single-frequency nulling as prior. The present restriction is passive frequency preservation, known spectral alternative, fixed **energy** in the independent shaped reference and testing of causal realizability.
* [Coherent equalization, Proposition 2](https://arxiv.org/pdf/2211.06003#page=14) optimizes passive frequency responses for other noise objectives. [Geronimo, Iliev and Knese, p. 2](https://arxiv.org/pdf/1301.3510#page=2) state the scalar Fejér–Riesz factorization used in causal filters. Separable resource allocation by a Lagrange multiplier and spectral factorization are prior. Searches included coherent comparison, near-optimal unambiguous discrimination, finite local oscillators, passive equalization, spectral factors and power allocation. Indexed articles and selected preprints only. No priority claim.

## Before computing

Primary mean reference energy 1. Hold out 0.25, 4 and 16. Compare a scaled copy at a flat beam splitter against the best frequency-dependent value, and implement at least one finite passive filter if a gain remains. Compare classical integrated output power with action and its vacuum probability. Check the zero delay and a different delay at the same filter. Do not reoptimize the held-out delay. Include a mismatch of the reference timing, efficiency and dark counts. Check useful frequency support, bandwidth, maximum delay or memory, and the distinction between a transfer function and a laboratory realization. Target $10^{-6}$ on converged energy and action integrals using distinct methods, refine filter order separately. Test a subset by independent constrained optimization.

Use a single comparison of shifted acceptance at energy 1 between the best causal design tested and the matched copy. Give a precision calculation with .0005 absolute bias and .01 one-sided error under each design. If the advantage is insufficient, report this. Avoid counting trials from numerical grids.

## Search ledger

~~~text
n7736  energy constrained local oscillator spectral pulse shaping optimal coherent state discrimination Kennedy receiver photon counting weak displacement comparison vacuum temporal modes
n7737  coherent optical comparator pulse spectral reference energy allocation frequency dependent beamsplitter optimal unambiguous discrimination temporal delay mode comparison vacuum detection
n7738  linear optics unambiguous comparison coherent states optimal passive interferometers amplitudes known asymmetric state elimination finite reference Kennedy nulling energy beam splitter
n7739  coherent state discrimination finite transmitted local oscillator power optimum beam splitter error few photons coherent reference pulse BPSK
n7740  optimal frequency power allocation parallel Gaussian channels MMSE reduction waterfilling interference coherent delay estimation reference beam pulse shaping quantum lidar
n7741  passive frequency dependent optimal beam splitter realization causal Schur transfer Darlington matrix inner filter spectral factor photonic cavity ring filter quantum optical network
n7742  optical interferometry temporal waveform comparison coherent wave packet pulse programmable spectral modes shaping optimized displacement Kennedy receiver local oscillator
n7743  site:arxiv.org unambiguous coherent state discrimination linear optics Kennedy vacuum practical finite local oscillator passive unitary phase reference displacement beam splitter optimum
n7744  site:arxiv.org coherent state comparison optimal unknown amplitudes programmable quantum identification reference phase vacuum comparison unequal copies Sedlak Jex optimum
n7745  site:arxiv.org optimal quadrature beam splitting local oscillator phase-space displacement finite energy unequal beamsplitter optimized reference unambiguous discrimination
n7746  site:arxiv.org causal passive quantum equalizer quantum linear systems Darlington spectral factor frequency dependent coherent optics inner transfer functions filter cavity matrix
n7747  site:arxiv.org causal optical interferometer frequency dependent beam splitter realization lossless unitary spectral factorization ring resonators polynomial Fejer Riesz paraunitary two ports FIR
n7748  site:arxiv.org optimal power allocation separable concave functions weighted MMSE minimization square root water filling channel estimation diagonal constraints
n7749  site:arxiv.org frequency dependent beam splitter optimal reference pulse discrimination temporal mode coherent pulses signal detection optimal energy spectrum constraint quantum temporal resolution
n7750  site:arxiv.org Fejer Riesz nonnegative trigonometric polynomial spectral factor outer polynomial unit circle theorem
n7751  site:arxiv.org paraunitary Laurent polynomial unitary matrix filter banks factorizations lifting delay orthogonal projections signal processing Vaidyanathan
n7752  site:arxiv.org power allocation square root inverse noise weighted sum MSE optimal diagonal water filling distortion parallel sensors
n7753  site:arxiv.org coherent state phase reference comparator energy beam splitter real optimality universal comparison Sedlak copies unambiguous coherent optical states
n7754  site:arxiv.org coherent state discrimination optimized waveform local oscillator under energy constraint optimum displacement Kennedy time-resolved control energy
~~~
