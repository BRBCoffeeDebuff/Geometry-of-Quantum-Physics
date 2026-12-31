# 38T · Can a single rotor give a one-step response?

29 December 2026 UTC · [Source da0efbe](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/da0efbe4d9ec3288d123b12b7448b5379793adc8) · [One square pulse](moving-proof.md)

## Question and prior work

Can a phase sequence of traveling potentials on a rotor initially at rest leave vacuum alone and put the rotor in momentum $+1$ on *every* occupied input in a controlled limit? Require only one final momentum reading. Count every higher momentum, input-dependent phase, cost of switches and total duration. Distinguish a fixed apparatus from a limit on fixed states. Ask whose action changes.

* **The two-state version is known.** [Fong and Lau, PRA 2026](https://doi.org/10.1103/gdbf-cjz4), [Eqs. 56 and 60](https://arxiv.org/pdf/2508.20261#page=13), obtain exact modular boson measurements with a qubit, including the class zero. See their discussion following Eq. 60 and Ref. 56 for an approximate predecessor. [Low, Yoder and Chuang, PRX 2016](https://doi.org/10.1103/PhysRevX.6.041067), [Theorems 1–2](https://arxiv.org/pdf/1603.03996#page=3), give the achievable polynomials and completion rules for equiangular qubit rotations. See [38O](pulses-protocol.md) for earlier control searches. Treat polynomial construction, completion and phase synthesis as prior methods. Try the normalized second-kind Chebyshev polynomial for a blank.
* Compare [26K §§1–3](../Fields/probe-proof.md), exact vacuum selection with a continuous drive of a detuned spin. [Tamir, December 2026 preprint, Eqs. 52–54](https://arxiv.org/pdf/2612.39553#page=13) reads bits successively from Fourier modes. [Zhang and Jing, preprint, Eqs. 2–3](https://arxiv.org/pdf/2606.01341#page=2) give conditional oscillator operations for repeated ancilla readouts. These supply strong alternatives with built-in finite pointers or multiple measurements.
* The moving rotor implements ordinary resonant diffraction. [Louie et al., NJP 2023](https://doi.org/10.1088/1367-2630/aceb15), [Fig. 1 and pulse design](https://arxiv.org/pdf/2303.16950#page=2), and [Baker et al., preprint, Fig. 1](https://arxiv.org/pdf/2502.04618#page=6) shape diffraction pulses for robust momentum transfer. See [38S](moving-protocol.md) for earlier resonance and energy theorems. Here occupation scales the strength. We need an explicit full-ladder error and energy budget as the number of addressed inputs increases. This is an application of known ideas. The public-index search of predecessors and subsequent work was partial. No priority claim.

## Freeze before derivation and tests

1. Keep the free rotor and units of 38S. On integer sector $n$ use $-2ng\cos(\theta-t+\phi_j)$ over $M-1$ intervals of duration $\pi/(Mg)$, even $M$. No resets, adaptive choices, conditioning on an observed input or removal of leaked states. Aim for vacuum versus $1,\dots,M-1$. Check the first alias $M$, the next occupied input, and coherent superpositions. Compare to an ideal two-state rotation and unrestricted momentum propagation. Bound work and duration as $M$ grows, including tails of the preparation.
2. Primary setting $M=4$, $n=2$, $g=1/64$. Compare the unconditional rate of $+1$ with the single parity pulse of 38S at the same peak strength, duration $\pi/(2g)$. Different durations are part of the control. Include a same-duration fixed phase, vacuum, detuning, reversed velocity and gain errors as diagnostics. Midpoint rule, adverse absolute bias 0.02 per rate, one-sided risk 0.01 per direction if predictions differ by more than 0.04. Keep missing trials. Hold out $M=6,8,12,16$ and all extra sectors. No second confirmatory claim.
3. Use full finite-ladder matrix evolution and an independent time integrator. Refine cutoff and time separately. Resolve probabilities to absolute $10^{-9}$ and check unitarity, kinetic work and phases. Record any loss of numerical stability in synthesizing angles. Determine where the step size and driving energy have been assumed. No experimental data.

## Search ledger

Queries n9849–52 used literature search. The rest used web search.

~~~text
n9849  quantum signal processing Chebyshev second kind exact modular zero measurement U polynomial equatorial rotations sinc composite pulses Dirichlet kernel first zero joint number selectivity
n9850  quantum rotor angular momentum Bragg diffraction quantum signal processing phase modulated shaped pulse transfer atom matter waves robust amplitude ensemble control
n9851  generalized parity measurement exact number state selective excitation qubit dispersive signal processing Fong Lau polynomial pulses oscillators binary digit
n9852  multi-photon conditional angular momentum rotation rotor number controlled shift dispersive cavity moving harmonic phase pulse all light occupation vacuum selective coherent threshold
n9853  site:arxiv.org exact generalized parity measurement U polynomial sinc amplitude phase quantum signal processing composite gates oscillator boson number qubit Fong Lau
n9854  site:arxiv.org Chebyshev second kind quantum signal processing exact filter completion single qubit equatorial rotations odd degree polynomial QSP
n9855  site:arxiv.org pulse length robust amplitude tolerance composite pulses broadband narrowband sinc ensemble robust rotations Low Yoder Chuang Bragg
n9856  site:arxiv.org composite pulses Bragg diffraction robust intensity momentum transfer phase optical lattice interferometry control leakage multilevel
n9857  site:arxiv.org selective vacuum state pulse phase sequence sinc equiangular quantum signal processing sine kernel multiple of k one ancilla continuous-variable parity gate amplitude controlled shift boson number
n9858  site:arxiv.org photon number selective control Fock states one pulse vacuum block qubit SNAP single selective excitation phonon dispersive Hamiltonian robust uniform accuracy arbitrary all excited
n9859  site:arxiv.org equiangular quantum signal processing normalized Chebyshev polynomial of second kind achievable measurement rotation sine polynomial U Dirichlet kernel
n9860  site:arxiv.org QSP single qubit composite pulse rotary echo uniform bounded interaction wavefunction occupation energy cost N pulses photon selective amplitudes robustness
n9861  site:arxiv.org generalized parity measurement exact QSP generalized parity measurement Chebyshev Fong 2026 generalized parity modular Dirichlet kernel
n9862  site:arxiv.org QSP generalized parity measurement Fock number exact pulse single qubit polynomial symmetry Dirichlet kernel normalized sinc spin discrimination Low Yoder
n9863  site:arxiv.org Bragg atom pulses coherent phase sequence leakage upper bound velocity selection standing waves Louie Baker shaped control
~~~
