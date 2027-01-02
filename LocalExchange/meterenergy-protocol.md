# 69D · How much energy must a pure route marker hold?

31 December 2026 UTC · [Source 55e16c31](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/55e16c3123356c743f532343f15c4761892a20a3) · [Plan](../RESEARCH_PLAN.md)

## Conditional claim

Start with the uniform ideal train of [69B](routeguess.md). An initially pure ground-state register writes one pure vector controlled by each middle route word without changing it. Fixed meter Hamiltonian with calibrated nonnegative levels relative to its ground. Allow arbitrary external drive. Ask for the maximum Holevo information under separate upper bounds on stored mean excitation and on negative signs. Also minimize excitation at the information ceiling of [69C](routebits.md). Try to disprove a universal action or even a fixed energy in a calibrated ladder.

## Prior work

* [Piccione et al., (4)–(8) and Appendix A](https://arxiv.org/pdf/1904.02778#page=2), [Phys. Rev. Research](https://doi.org/10.1103/PhysRevResearch.2.022057), is the closest mathematical result. For a pure state with two local Hamiltonians it pairs the lowest levels and solves the minimum total energy at fixed entanglement entropy. Apply it also to weighted sums. [Their follow-up](https://doi.org/10.1103/PhysRevA.103.062402) treats preparation costs. Remaining questions here are whether the first local observable really is the sign cost, whether a minimizing purification respects the fixed word probabilities, and what is measurable.
* [Giovannetti et al., (1) and channel capacity](https://arxiv.org/pdf/quant-ph/0308012#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.92.027902), optimize optical codes under an input energy constraint. [Uniform multipath interference with symmetric detectors, p. 4](https://arxiv.org/pdf/2601.13083#page=4), [NJP DOI](https://doi.org/10.1088/1367-2630/aeac7b), treats discrimination of equiprobable detector states. Neither setting fixes the present local triple signs and meter levels together.
* [Sagawa and Ueda, (2)–(4)](https://arxiv.org/pdf/0809.4098#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.102.250602), constrain work on measurement and erasure. Stored energy before readout is a different observable. Searched follow-ups, resource and passive-state treatments, and communication analogues. Indexed records and accessible manuscripts only. No priority claim.

## Test design

Try a Gram matrix and ordered spectra. Check explicitly that the diagonal constraint on words survives. Compare with direct pulse and meter matrices, random complex markers and a separate optimization of the probability simplex. Include inactive and simultaneous constraints, odd lengths, zero gap, degenerate levels and a two-level restriction. Hold out four middle bits, 16 evenly spaced levels with gap D, sign rate .0015 and mean allowed energy .009 D. Test any energy uniqueness by reversing the order of excited levels alone and by destroying purity. Numerical agreement $10^{-8}$ for identities and $10^{-6}$ for optimization. Seed 69004, five standard errors.

One primary design for the unconstrained-energy sign optimum at four bits compares the increasing assignment with its excited-level reversal. Use one million independent blocks, fresh ground meter each time. On a separate energy arm read the final level before any reset. Assume a verified range 0 to 15 and independently bounded absolute mean bias .001 in spacing units, including missing reports. Classify below .035 as the lower-energy assignment and otherwise as the reversal in this two-model comparison only. Require both worst-case error bounds below .001 using bounded-variable tails or reject this design. Sign tests reuse the independent setting of 69A and are descriptive here.

## Search log

~~~text
site:arxiv.org "which-path" energy cost detector memory pure states energy constraint which way optimal information storage interference
site:arxiv.org "which-way" erasure energy cost interference Hamiltonian information complementarity path detector harmonic oscillator Holevo entropy
site:arxiv.org "Holevo information" energy constraint phase encoding passive states harmonic oscillator maximum entropy photon lossless capacity number phase shift alphabet
site:arxiv.org quantum "Holevo" constrained finite alphabet optimal phase covariant ensemble passive energy Hamiltonian interferometer which path phase modulation
site:arxiv.org "passive" "Gram matrix" pure states capacity energy constraint entropy which-way coherence path distinguishability
site:arxiv.org "passive states" rearrangement inequality fixed spectrum minimal energy work ergotropy maximum entropy Pusz Lenard Allahverdyan
site:arxiv.org "energy cost" quantum measurement memory storing outcomes Hamiltonian Jacobs Sagawa Ueda erasure pure register outside access 2026
site:arxiv.org mean energy maximum entropy quantum pure state ensemble two Gram matrices energy constraint dual spectra bipartite entanglement minimal cost local Hamiltonian noninteracting product
site:arxiv.org "maximum entanglement" "energy" pure bipartite noninteracting local Hamiltonian entropy fixed energy ground state theorem
site:arxiv.org "energy-efficient" "entanglement" "pure states" minimum energy given entropy bipartite thermal entanglement generation optimal interaction energy
site:arxiv.org "minimum energy" entangled states "entanglement" local energy constraints noninteracting passive thermal maximum entanglement fixed energy two subsystems
"minimum energy" "entanglement" bipartite non interacting Piccione energy bounds entanglement at fixed energy arxiv
"Generation of minimum energy entangled states" "entanglement" thermodynamics 2025 2026 energy cost local Hamiltonians log entropy applications
site:arxiv.org "local energies" maximum entanglement entropy bipartite systems two fixed local energies pure states Gibbs finite dimension Piccione
site:arxiv.org coherent state encoding Holevo bound phase modulation "Gram" cost Hamiltonian energy BPSK capacity entropy multiphase
"which-way" "energy cost" interferometer "distinguishability" passive energy detector path information measurement thermal interference
site:arxiv.org entropy and energy constraints quantum communication optical encoding signal energy Holevo capacity bosonic noiseless Yuen Ozawa
site:arxiv.org "Energy bounds for entangled states" Piccione energy entropy arbitrary pure states
site:arxiv.org "entanglement-energy" entropy pure Hamiltonian bipartite passive local ergotropy maximal entangled states 2025 2026
site:arxiv.org "path information" constraints energy interferometer detector entropy capacity Holevo energy-constrained phase encoding wave particle duality finite dimension
site:arxiv.org "energy bounds for entangled states" generation battery pure cost entanglement 2026
site:arxiv.org "minimum energy entangled states" "entanglement" 2026 2025 qudits bounds noise
~~~
