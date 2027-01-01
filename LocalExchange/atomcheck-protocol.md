# 72Y · Can one mean work test control an oscillator's entire thermal state, including hidden correlations?

1 January 2027 UTC · [Source ec284bef](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec284bef26ac062e49540f45ea5895c88cbf4e4d) · [Plan](../RESEARCH_PLAN.md)

## Decision after the screen

The planned weak-pulse and noise test faces two costs. [Energy–entropy balance, Theorem 3.1 (33b)](https://arxiv.org/pdf/2311.18706#page=9), [published](https://doi.org/10.1038/s41467-024-51592-3), applied to both raising and lowering operators already relates a thermal energy moment to occupations when the limits exist. See [33E](../ActionScale/local-proof.md) on equality and [72W](onepush-protocol.md) on Gaussian entropy production. An experiment still needs the work curvature at vanishing drive and independent control of high levels. Defer this branch. Replace the displacement by a finite contact with a calibrated thermal two-level reference. This adds a device. It could remove the limiting derivative, reverse pulse, clock-change measurement and stationarity of the unknown energy with respect to the clock.

* [Barra and Lledó, §II C after Eq. (14)](https://doi.org/10.1103/PhysRevE.96.052114) identify equilibrium with product invariance and discuss the commutator with a sum of energies. [72W](onepush.md) includes cyclic work as a relative entropy. Zero work at equilibrium is established. A closed energy-preserving exchange has this property trivially. Here the operation is independently commanded and its total work must be measured.
* [Bruneau, §3.1, Theorems 3.1–3.3 and Lemma 5.5](https://arxiv.org/pdf/1312.6521#page=6), [JSP](https://doi.org/10.1007/s10955-014-0982-2), gives the earlier Bruneau–Pillet invariant-state theorem for the one-atom maser, mixing, arbitrarily slow convergence and quasi-resonances. [Ergodic properties, Prop. 3.5](https://arxiv.org/pdf/1306.3776#page=7) and [related work](https://doi.org/10.1007/s00220-017-2851-8) study quantum birth and death processes. The single-mode invariant state and the danger of nearly closed edges are prior work.
* [Entropy production, §IV](https://arxiv.org/pdf/1609.01620#page=4), [PRE](https://doi.org/10.1103/PhysRevE.94.062116), discusses effective temperature mismatch. [Later trajectory work, Eq. (2.6) and Theorem 2.2](https://arxiv.org/pdf/2403.20094#page=4), [PMP](https://doi.org/10.2140/pmp.2025.6.1073), treats fixed interaction times and monitored records. [Velocity spread, Fig. 10](https://nottingham-repository.worktribe.com/index.php/OutputFile/4605514#page=52) is a reminder that distributed contact times are physical. Applying a distribution to avoid trapping is not a discovery.
* Remaining comparison — a **single contact per preparation**, fresh random area, ask for an explicit trace-distance bound from mean total work, uniform over the number of oscillator levels, arbitrary coherence and spectator size. Contrast any fixed finite menu without a tail bound. Some sources could be read only in excerpts. This is a limited screen, with no priority claim.

## Register before calculation

Use the standard resonant Jaynes–Cummings exchange matrix as a specified unitary in the clock frame, irrespective of the unknown physical work. At area t the pair $|n,g\rangle,|n-1,e\rangle$ rotates by $t\sqrt n$. Thermal reference and unknown Gibbs system start independently at the same calibrated positive inverse temperature. Try a Gaussian of unit variance for t, or its absolute value. Use mean dimensionless joint work with both subsystems included. Compare against direct quantum propagation. An isolated wave equation supplies no reference heat capacities or binary readout distribution.

At reference gap $s=1$ in thermal units compare a thermal ladder to one with an extra .8 on every level above the ground. A fixed area $\pi$ must miss this defect. Use a hidden two-level switch as in [72W](onepush.md) with $s=\log 2$ and offset $\log 9$ as a held-out case. Measure the change in reference excitation separately. Include a coherent rotation mixing oscillator levels and hidden states that breaks clock stationarity. Test high-lying populations against one area, a finite menu and the continuous distribution. Compare a sparse sum of transitions, direct unitary propagation and numerical integration. Change oscillator cutoffs 12, 24, 48 separately from quadrature order. Require agreement within $10^{-7}$ for the main work at the largest cutoff and quadrature. Check the proposed distance bound to $10^{-9}$ for matrix controls at their own cutoffs. Fail if the claimed uniform bound depends on the hidden dimension or a maximum level.

Use 5,000 then 500,000 fresh trials per model, seed 72025, five standard errors plus .0001 on the simulated mean. Independent Gaussian meter noise of standard deviation .1, absolute combined bias at most .005. Use halfway between the two primary predictions, target Chebyshev error below .001 per direction. Report shortfall and necessary precision. Record why a finite number of random shots and a fixed discrete law for all future shots are different. No selection using secondary controls. Separate a fitted counterexample from a state certification claim. Calibrate reference energy, temperature, pulse distribution and its independence, coupling law, control work, leakage and missed trials.

## Search log

~~~text
Bogoliubov inequality improved Falk Bruch symmetrized double commutator thermal inequality equality harmonic oscillator Harris Dyson Lieb Simon
oscillator thermal bounds coth f sum rule spectral moments detailed balance commutator coth convexity lower bound equality single mode
energy weighted sum rule static structure factor rigorous lower upper bounds coth finite temperature equality detailed balance Feynman Bijl
Robertson improved thermal uncertainty inequality single frequency energy thermal variance double commutator equality quantum Ginibre Falk Bruch bosons
thermal equilibrium detailed balance using first moment commutator position momentum harmonic oscillator inequality temperature thermometry hyperbolic cotangent spectral moment
"Falk-Bruch inequality" proof coth commutator Dyson Lieb Simon sharper general form
"Bogoliubov inequality" optimal thermal uncertainty hyperbolic tangent coth spectral moment Bogoliubov inequality improved 2024
quantum Gibbs states oscillator ladder operator entropy production Spohn detailed balance commutators gradient flow bosonic Ornstein Uhlenbeck energy relative entropy Fisher information thermal attenuator drift
bosonic quantum Fisher information thermal Gaussian states extremal entropy production commutator annihilation operator Gibbs logarithmic Sobolev inequality single mode
"Bogoliubov inequality" improved bound anticommutator uncertainty thermal optimal Tanimura zero temperature coth
quantum thermal states certification KMS energy entropy balance inequality local spectral operator eigenoperator Araki Sewell testing thermal equilibrium SDP quantum spin systems
"Gibbs" "energy-entropy balance" inequality thermal state KMS semidefinite verification operator logarithm Matsui
site:arxiv.org certified algorithms equilibrium states local Hamiltonian energy entropy inequality (Araki Sewell) logarithm
site:arxiv.org improved Bogoliubov inequality hyperbolic tangent optimal equilibrium quantum uncertainty 2024 commutator
site:arxiv.org "Bogoliubov inequality" tighter thermal uncertainty coth quantum "temperature" 2025
site:arxiv.org "energy-entropy balance" inequality commutator eigenoperator equality certification Gibbs operators
site:arxiv.org "Falk-Bruch" thermal inequality commutator inverse coth symmetrized products Toth
Araki Sewell KMS conditions local thermodynamical stability 1977 Gibbs energy entropy inequality bibliographic Corollary
site:arxiv.org "relative entropy" "displacement" "fisher information" thermal state minimum second derivative
site:arxiv.org "Bogoliubov" "uncertainty" quantum fluctuations coth new inequalities Pusz equilibrium temperature 2026
thermal equilibrium zero work passivity swap thermometer equality Gibbs energy preserving collisions bosonic harmonic oscillator Jaynes Cummings thermal condition
single qubit thermometer resonant Jaynes Cummings equilibrium no heat exchange thermal oscillator certification Rabi trapping collisional models work cost Gibbs fixed point
Jaynes Cummings repeated interaction thermal oscillator detailed balance unique invariant state thermal micromaser nonresonance theorem Bruneau Pillet
thermal maps zero entropy production theorem commutes unitary inverse repeated interaction exact equilibrium energy conservation switching work thermodynamics Barra
quantum thermometry quantum zeroth law satisfying no heat exchange implies Gibbs state passivity energy preserving coupling equality work for testing energy Hamiltonian Gibbs
multi mode Jaynes Cummings thermal collision models unique invariant Gibbs states detailed balance repeated interaction multilevel atom
thermalisation Gibbs collision model exact detailed balance interaction graph swap fixed point necessary sufficient conditions energy conservation thermal product state 2026
site:arxiv.org "maps with thermodynamic equilibrium" "commute" Barra Lledo entropy production equilibrium invariant Gibbs map
site:arxiv.org "one-atom maser" Bruneau non resonant theorem one mode thermalization eigenvector Rabi frequency
site:arxiv.org "Jaynes-Cummings" "trapping states" thermometry qubit thermal oscillator thermal state certification
site:arxiv.org exact equilibration thermal quantum repeated interaction systems "non-entangling" energy conservation equilibrium detailed balance vanishing entropy production
site:arxiv.org all Gibbs preserving unitaries with equilibrium conditions repeated interaction GNS zero entropy production Bruneau Joye Pillet
site:arxiv.org multimode micromaser with degenerate excited levels multilevel atom exactly solvable Hamiltonian multimode Jaynes Cummings star coupling
site:arxiv.org qubit states no work cost witness equivalence Hamiltonians comparison temperature zeroth law relative entropy passive swap
site:arxiv.org "one-atom maser" "Rabi" asymptotic mixing subsequent 2024 2025 2026
site:arxiv.org "one atom maser" spectral gap rate mixing random time Poincare invariant state slow convergence Bruneau randomness
site:arxiv.org thermalization Jaynes Cummings interaction random interaction times harmonic oscillator contraction gap thermal state bounds distance Fock
site:arxiv.org micromaser random interaction times geometric convergence spectral gap quantum birth death channels invariant state random coupling
site:arxiv.org "quantum birth and death" mixing rates spectral gap geometric stationary states micromaser tridiagonal
site:arxiv.org "Jaynes-Cummings" "spectral gap" random gaussian interaction thermalization thermal oscillator convergence 2026
site:arxiv.org approximate detailed balance entropy production relative entropy Gibbs trace distance spectral gap noncommutative Poincare Gibbs sampler thermal equilibrium certificate
site:arxiv.org "micromaser" "spectral gap" Poincare inequality exponential convergence thermalization oscillator qubit random interaction times
site:arxiv.org "Jaynes" "thermalization" "random interaction time" bosonic Gibbs energy state bounds quantum collision
site:arxiv.org spectral gap bosonic quantum detailed balance truncated oscillator channel thermalization Gibbs state certification Hamiltonian learning entropy production stability trace distance
"micromaser" "random" interaction times invariant state convergence trapping gaussian atom maser distribution interaction time micromaser theorem
"Jaynes-Cummings" "random interaction times" quantum birth and death chains trapping in cavity QED Gibbs stationary distribution
"random" "micromaser" Averaging transition probabilities Ergodic Properties of Quantum Birth and Death Chains density Kraus Haag 2016
"Jaynes-Cummings" thermodynamic work "relative entropy" atom collisions tests thermalization energy mismatch unknown Hamiltonian single mode 2025
Wigner Yanase relative entropy squared commutator affinity Hellinger distance bounds entropy production quantum Gibbs commutator symmetrized
noncommutative Poincare inequality Gibbs state certification purification Hilbert Schmidt norm operator detailed balance thermal state dissipator gap parent Hamiltonian
"quantum birth and death chains" exponential convergence spectral gap micromaser Gohm 2026
"thermalization" "random Jaynes–Cummings" collisions coherent fields invariant states trapping temperature thermalization statistical atoms
"one-atom maser" "metastable" "quasi-resonances" arbitrarily slow trapping Bruneau Pillet theorem
"one-atom maser" distribution of random interaction times non resonant spectral gap perturbed cavity energy convergence interaction time
"Jaynes-Cummings" recurrence simultaneous Diophantine approximation trapping micromaser Rabi frequencies multiple revivals
"quantum birth and death" "random" mixing spectral gaps Poincare inequality abelian bosonic stationary geometric quantum Markov processes micromaser 2026
thermal states certification trace distance Gibbs Poincare "detailed balance" spectral gap parent Hamiltonian purification thermal equilibrium state 2025
"micromaser" "velocity spread" trapping states probability width velocity distribution gaussian theory Physics review
~~~
