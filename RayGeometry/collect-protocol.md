# 34S · Can time smoothing protect transfer across several frequencies?

29 December 2026 UTC · [Source f438335](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f438335c73d0212f01016881eb94c3c2cb8b708a)

**Claim.** For the source budget and lowering covariance of [34J](budget-proof.md), couple to an initially empty set of ordinary oscillators of the matching frequencies. Look for a frequency-dependent resonant exchange, with real controls, that reproduces the harmonic smoothing of the remaining source and transfers the complement to memory even when the reverse links of [34R](exchange.md) are unknown. Test necessity for protection at every time across arbitrary allowed extensions, separately from final transfer alone. Try to remove the open family of saturated preparations. Quantify the energy, bandwidth and time needed.

## What was already known

* [Weedbrook et al. Eq. 36](https://arxiv.org/pdf/1110.3234#page=8) give the beam splitter angle and the ordinary vacuum dilation. [Dive, Mintert and Burgarth, Eq. 17](https://arxiv.org/pdf/1503.01010#page=5) already obtain the exchange envelope proportional to $\gamma/\sqrt{\exp(2\gamma t)-1}$ with a two-level ancilla, and discuss its initial divergence. Treat the envelope and its ordinary oscillator use as prior. [Later work, Theorem 4.4](https://arxiv.org/pdf/2010.00279#page=10) studies time-dependent finite-dimensional dilations.
* [Yamamoto and James, Eqs. 14 and 20](https://arxiv.org/pdf/1403.1698#page=13) treat temporal input profiles for perfect capture with a linear network. Our system is a collection of resonant source and memory modes. Access to the modes is an additional assumption. A pulse reaching one local device is a further problem.
* [34J](budget-proof.md) reconstructs a source overlap. [34R](exchange-proof.md) shows that agreement on coherent states does not fix general exchanges. The remaining question is whether a *common* smoothing depth protects all frequencies together despite extra source sectors, and whether it is forced by such protection. Searched dilation theory, boson memories, loss channels, dark subspaces and time-dependent capture in indexed publications and preprints. Selected equations checked. No priority claim.

## Before simulation

Test the two-mode extension with distinct frequencies 1 and 3. Compare memory populations, source residual and hidden occupation for a pair with one of each, under the proposed law, the same integrated angles applied at constant rates, and a deliberate control error. Hold out equal modes, ratio 2 and ratio 5. Include the ordinary source and at least one smaller hidden coupling. Track the whole trajectory, including partially transferred states. Set the maximum ordinary exchange rate relative to the corresponding frequency to at most one for the primary comparison. Resolve any initial or final singularities and count control cost. Test separately the [34J pulse](budget.md) with a range reaching toward zero frequency. Distinguish exact statements for finitely many modes from estimates for a continuum.

For the two-mode example compare direct time integration and an independent unitary discretization to the analytic prediction, target absolute error $10^{-7}$ or report failure. Fixed main readout is both excitations stored when the slower transfer first reaches a quarter turn. Compare the protected and constant-angle schedules for the specified extension, .005 absolute combined bias and .01 one-sided risk per law, no final postselection. If the difference vanishes report it. Compare the ordinary bosonic and classical amplitude predictions before claiming a distinction.

## Search ledger

~~~text
n7791  multimode bosonic swap memory pulse control frequency dependent susceptibility imaginary time attenuation quantum coherent transfer arbitrary spectrum hidden source dark sector leakage matched coupling harmonic extension
n7792  Stinespring dilation second quantization damped semigroup exp(-tH) beamsplitter pure loss channel time-dependent coupling imaginary time oscillator bath Fock quantum attenuator ancilla vacuum dilation
n7793  passive coherent perfect absorption quantum memory wavepacket time reversal time dependent g(t) cotangent beamsplitter time controlled exchange zero dynamics multiple frequencies light
n7794  operator theory contraction energy weighted annihilation map full symmetric Fock subspace invariant under time dependent energy preserving dilation pure loss semigroup
n7795  dark states STIRAP leakage free transitionless driving invariant subspace simultaneous bosonic transfer multimode beam splitter exchange shaped coupling quantum state transfer
n7796  site:arxiv.org oscillator damping time dependent coupling beamsplitter dilation fixed thermal interaction arccos exponential attenuation time dependent Hamiltonian qubit collision semigroup
n7797  site:arxiv.org quantum channels semigroup finite environment dilation time dependent Hamiltonian diverges origin amplitude damping arcsin exponential Markov Dive Burgarth
n7798  site:arxiv.org harmonic extension Poisson semigroup imaginary time evolution beam splitter optical attenuation quantum attenuation memory pulse frequencies time dependent passive linear transformation
n7799  site:arxiv.org memory mode photon transfer catch release pulse oscillator passive cavity tunable coupling perfect state transfer beamsplitter emission shaped linear equations
n7800  site:arxiv.org beam splitter array frequencies singular values bosonic memory multimode photon storage unequal coupling linear optical loss quantum memory eigenmodes Gorshkov
n7801  site:arxiv.org free Fock subspace symmetry amplitude damping quantum dilution non-bosonic oscillator hidden sectors memory quantum passive universal leakage free control
n7802  site:arxiv.org "dilation" "attenuator" quantum bosonic pure loss second quantization contraction multimode frequency dependent quantum limited Gaussian channel Stinespring
n7803  site:arxiv.org time dependent Hamiltonian finite environment smooth dilation Markov semigroup amplitude damping divergence exchange interaction 2025
n7804  "Quantum simulations of dissipative dynamics" amplitude damping time dependent smooth finite dilation 1503.01010 analytic dilation follow up Dive Mintert Burgarth
n7805  "zero-dynamics principle" quantum memories perfect transfer field multiple inputs dark modes passive linear networks subsequent papers
n7806  "time-dependent" "dilation" amplitude damping harmonic oscillator bosonic beam splitter ancilla interaction cos exponential decay non-Markovian exact solvable damping Hamiltonian quantum optics
n7807  "Fock" "dilation" bosonic interaction harmonic oscillator contraction semigroup quantum stochastic pure loss memory mode matched rates frequency dependent optimal transfer quantum coherent state
n7808  "dilation" "amplitude damping" decay ancilla smooth Stinespring compression nonunitary dynamics superposition dark states quantum optimal control leakage cavity oscillators
n7809  "loss" "imaginary time" e^{-tH} linear optics exponent frequency slider harmonic extension mode photon loss complex time attenuator
~~~
