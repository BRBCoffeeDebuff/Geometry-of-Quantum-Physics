# 83I · Does one prescribed turn of the mean field require one photon?

1 January 2027 UTC · [Source c3525fc6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/c3525fc627e5e59b05e9f087f560bf9818fbfe72) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Keep [83G's two real fields](turngain.md) and prescribe the response of **mean quadratures** under a planar orthogonal mark $u(t)$. Now assume the conventional bosonic oscillator per positive frequency per rail, a vacuum, a common calibrated $\hbar$, and an arbitrary deterministic quantum channel. Initially prescribe just the vacuum to one-excitation transitions. Compare the least mean photon count on vacuum with the harmonic extension cost divided by $2\pi$ and with the absolute winding. Can the bound from the conjugate transition alone be sharp for every turn? Check the stronger requirement of the right mean fields on other states before inferring a one-count law. A global channel on completed modes is allowed. Construction of hardware respecting every deadline is separate.

## Closest results

* [36I, projection argument](../OpticalStates/emission-proof.md) and [36J, both responses](../OpticalStates/minimum-proof.md) treat a canonical retiming or squeeze. They already show how to access transitions and lower-bound added photons for arbitrary channels. Here the requested real rotation preserves the classical norm and usually violates the canonical form. Keep the joint Gram matrix of all residual quadratures. Compare the absolute sum of its required antisymmetric part with the simpler squared projection bound.
* [Cerf and Iblisdir, Eqs. (10)–(13)](https://arxiv.org/pdf/quant-ph/0012020#page=2), [published](https://doi.org/10.1103/PhysRevA.64.032307), give the quantum-limited single-mode conjugator, quadrature noise and coherent output fidelity. [Caruso et al., Eqs. (14)–(15) and §2.3](https://arxiv.org/pdf/0804.0511#page=5), [published](https://doi.org/10.1088/1367-2630/10/8/083030), give the Gaussian channel positivity condition and minimal noise construction. Use these as prior results. A Gaussian ansatz alone does not optimize over arbitrary channels with only specified transitions.
* [Levitov, Lee and Lesovik, Eqs. (59)–(61)](https://arxiv.org/pdf/cond-mat/9607137#page=27), [published](https://doi.org/10.1063/1.531672), optimize exactly the boundary seminorm for a conductor. [32O](../Receivers/leviton-proof.md) and its [citation review](../Receivers/leviton-protocol.md) give the analytic crossing factor and equal voltage power comparison in a filled Fermi sea. Here count emitted bosons on an initially empty field and allow environment noise. See [83G](turngain-protocol.md) for modulation and degree references. A negative-frequency continuation of the usual narrow-band approximation needs physical justification.
* Search covered amplifiers, frequency crossing, minimal Gaussian noise, winding, photon creation and charge pumping. Some sources available only in abstracts or excerpts. No priority claim for combining known channel and projection tools. The target is the sharp comparison and its scope for the same drawing.

## Tests

Use the degree-one rational turn and the same-power pair of 32O, changed to a line by the Cayley map. Benchmark one clean turn and its inverse, then $r=0.3,0.6,0.8$ with $0.45$ held back. Compare a numerical crossing spectrum, finite covariance positivity and the harmonic integral, varying bandwidth separately from angle sampling. Try small contamination. Check analytic vacuum statistics against an independent conjugator simulation and a non-Gaussian control correct only on the weakest probes. Aim for $10^{-8}$ agreement for converged finite checks. Include a single prospective test with efficiency, background, no-event and coincidence outcomes. Keep event laws separate from lower bounds on the mean and account for where the unit of action enters.

## Search log

~~~text
minimum noise photons bosonic phase conjugation phase modulator winding number Blaschke products quantum Gaussian noise unit gain chiral phase rotation non-symplectic
"phase conjugation" universal "Gaussian" minimum noise photons unit gain bosonic conjugator Fock thermal channel quantum limited uniqueness
"bosonic" "winding" "phase modulation" minimal added noise photons topological bound time domain frequency scattering conjugated bosonic modes
"bosonic Gaussian" "minimum noise" trace symplectic defect non symplectic transformation first moments noise matrix positivity Gaussian dilation canonical
"phase modulation" chiral bosons quantum voltage pulses levitons winding number minimal excitations bosons added noise quantum optical phase modulator negative frequencies
time dependent mixing linear optics orthogonal transformation Bogoliubov "minimum noise" negative frequencies instantaneous phase conjugation photon flux
"Toeplitz index" "phase conjugation" quantum limited additive noise boson number Fredholm index Bogoliubov modes phase cancellation
nonunitary quantum phase conjugation optimum universal NOT coherent states conjugation channel minimum noise transpose single mode arbitrary channels photon number
"photon creation" "Blaschke products" quantum field switching phase modulation negative frequencies frequency conversion time dependence photon pair winding number
index theorem "photon production" winding time-dependent optical modulator ideal phase pulses negative frequency Hilbert transform channel noise
site:arxiv.org phase conjugation continuous quantum variables Cerf Iblisdir minimum noise coherent states 1 photon
site:arxiv.org Gaussian phase conjugation channel quantum limited transpose boson modes Kraus vacuum output thermal states
site:arxiv.org bosonic Gaussian channels minimal noise Y i X sigma X dilation Holevo Caruso Eisert
site:arxiv.org "minimum noise" symplectic defect bosonic Gaussian channels canonical commutation positivity additional noise trace norm
site:arxiv.org topological "index" "photons" "noise" "Bogoliubov" time phase winding Fredholm Bose bosons
site:arxiv.org "levitons" minimal excitations hole electron pairs energy noise winding number arbitrary pulse charge photon coherent analog
site:arxiv.org "phase modulation" negative frequency phase quantum electro optic modulator conjugation sum frequency modes
site:arxiv.org "phase-conjugating" "optimal" channel arbitrary first moments Gaussian quantum limit phase conjugate amplifier uniqueness non-Gaussian
site:arxiv.org non Gaussian phase conjugator optimal universal phase conjugation coherent state fidelity channel uniqueness heterodyne measure prepare amplifier coherent arbitrary
"quantum limit" "phase conjugating amplifier" "noise" general phase preserving arbitrary quantum amplifiers Caves added noise phase conjugating arbitrary state
"Hankel" "levitons" "Blaschke products" electron hole pairs probabilities Vanevic Klich Abanov counting statistics
"pair excitation" "phase" levitons Fourier phase integral noise absolute frequency excess collisions "electron-hole" Blaschke winding Levitov Lesovik
site:arxiv.org Levitov Lee Lesovik minimum noise optimal coherent state current winding H1/2 harmonic Blaschke products 1997
"phase-conjugating" single-mode quantum-limited Kraus bosonic channel "Holevo" minimum output noise number phase conjugator Ivan Sabapathy
"minimal noise" arbitrary bosonic Gaussian channel symplectic condition trace norm covariance Tr X Omega matrix positive
"phase conjugation" "spontaneous" photon amplifier phase conjugating lower bound quantum noise optical phase conjugation output number distribution
"phase conjugator" "noise" "arbitrary" quantum-limited amplifier non Gaussian thermal added photons arbitrary unitary noise modes
"winding" "phase modulation" "quantum noise" electron holes "Hankel" noise minimal arbitrary pulses photon time voltage full counting statistics
"phase conjugation" "one photon" noise coherent state unit fidelity time reversal light optimum Caves phase conjugation channel experimental
"bosonic Gaussian" "orthogonal" non-symplectic transformation "added noise" minimal Wick rotation covariance symplectic defect
~~~
