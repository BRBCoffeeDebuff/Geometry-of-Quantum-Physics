# 48E · Can one common measurement erase shifts in two directions?

30 December 2026 UTC · [Source 7a35764](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7a35764f81e01249865c4198771c2741edcae7bf) · [Plan](../RESEARCH_PLAN.md)

## Question

Use the single-leak case of [48D](sumloop-proof.md). A balanced coherent source controls one of three sequences. The final memory has zero displacement in each. The only distinguishing shifts are in the lost oscillator, identity, a position translation by $a$, or a momentum translation by $b$, in units $[Q,P]=i$. Use one common measurement of the final memory and retained partner, followed by arbitrary classical outcome dependent diagonal source phases. No coherent interaction with the source after the two kicks. Score all outcomes by probability to return the source to the original uniform superposition. This includes relative phase errors.

With one gap each pair separately admits visibility approaching one by rotation to a single real difference. Is there one procedure that works for all three? Compare a commuting rectangle $ab=2\pi$ and a half turn $ab=\pi$, with equal side lengths. Try to reduce the entire optimization to displacement expectation values on one mode, and test whether a geometric area fixes the answer. Credit any known lattice spectrum. Does an area rule here require action transfer to be quantized?

## Literature before calculation

* [Buscemi et al., pp. 3–4](https://arxiv.org/pdf/quant-ph/0611070), [published](https://doi.org/10.1007/s11080-007-9028-4), and [Zhao et al.](https://doi.org/10.1103/PhysRevA.88.022321) discuss complete environment access and random unitary recovery. Even a three-level dephasing channel can be invertible with such access. [Recovering full coherence, Eqs. (4),(6)](https://doi.org/10.1103/PhysRevA.92.062331) treats **one pair** with partial access.
* [Massar and Spindel, Theorem 1, Eq. (19)](https://doi.org/10.1103/PhysRevLett.100.190401) and [42R](pairweyl.md) already constrain expectation values of two translations. [Asadian et al., Fig. 1](https://doi.org/10.1103/PhysRevLett.114.250403) use triangle areas and anticommutation. [Conrad et al., Eqs. (13)–(14)](https://doi.org/10.22331/q-2022-02-10-648) treat the integral symplectic condition for commuting displacement lattices.
* [Kohmoto and Sedrakyan, Eqs. (1)–(4)](https://doi.org/10.1103/PhysRevB.73.235118) and [honeycomb walks, §3.1](https://doi.org/10.1103/PhysRevE.105.014112) treat sums of three magnetic hopping amplitudes and their squared spectra. [Paris et al.](https://doi.org/10.1088/1464-4266/5/3/370) give conditional preparation. [Broadband teleportation, unit gain discussion p. 4](https://arxiv.org/pdf/quant-ph/9902030#page=4), [published](https://doi.org/10.1103/PhysRevA.62.022309), gives Gaussian convolution for finite squeezing.
* Check the remaining link between a common erasure protocol with one genuinely lost mode and the lattice norm. Search and citation trails cover selected articles and available passages. No priority claim.

## Tests fixed before derivation

Use equal-prior coherent alternatives with one half-transmitting splitter. Compare direct wave propagation of a finite comb with a small magnetic cell calculation and a phase-space area scan. Test the commuting and anticommuting cases, a non-square rescaling, $ab=2\pi/3$, no ancillary assistance and independent pair optimization as controls. Refine packet length, packet width and numerical spacing separately. Target $10^{-6}$ on resolved identities. For one blind return test compare the best classical feedback bound at half turn with a .90 or better return, total bias .005 and risks .01. Include a phase-area tolerance bound. No fitted parameter.

## Queries

~~~text
1 quantum erasure mutually unbiased basis continuous variable lost port Weyl operators grid GKP simultaneous eigenstate assisted correction displacement lattice erasure feedback coherent control
2 site:arxiv.org joint displacement sensing GKP compass modular variable simultaneous measurement commuting displacements ancilla free area unit cell Planck noncommuting anticommuting visibility
3 site:arxiv.org uncertainty relations unitaries Weyl Schwinger pair anticommuting expectation Massar Spindel joint phase Harper
4 site:arxiv.org environment assisted quantum erasure random unitary dephasing channel correlations Buscemi D'Ariano Gregoratti Werner quantum eraser determinant
5 site:arxiv.org simultaneous eigenstates displacement operators lattice area modular variables GKP quantum error correction symplectic dual lattice
6 site:arxiv.org remote preparation ensemble decomposition purification continuous variable thermal state HJW Gaussian heterodyne GKP states quantum steering
7 site:arxiv.org quantum erasure conditional quantum eraser conditional displacement geometric phase coherent state ancilla simultaneous decoherence complementarity Weyl displacements
8 site:arxiv.org GKP codes lattice perspective symplectic integral lattices displacement commutation concatenation Conrad Gottesman Kitaev Preskill
9 site:arxiv.org environment assisted correction lost qubus partial environment decoherence quantum erasure environment only subset access entanglement assistance single letter random unitary
10 site:arxiv.org Weyl anticommuting modular observables uncertainty relation continuous wave function expected value displacement measurement contextuality phase space commutation
11 site:arxiv.org prepare non-Gaussian state EPR finite squeezing remote state engineering conditional phase space covariant measurement arbitrary displacement outcome thermal state ensemble half of two mode squeezed
12 site:arxiv.org displacement generators non commuting simultaneous eigenstates Harper Hamiltonian modular variable measurement phase space translations anticommuting optical states
13 site:arxiv.org Braunstein Kimble exact finite teleportation additive noise channel quadrature variance e -2r unit gain TMSV arbitrary states equations
14 site:arxiv.org Gottesman Kitaev Preskill anticommuting three displacement operators characteristic violation uncertainty relations stabilizer twirling Harper state inequalities bounds practical modular position quadratures
15 site:arxiv.org "recovering full coherence" qubit measuring part environment feedback classical dephasing erasure quantum coherent channel assistant
16 site:arxiv.org reversible decoherence measurement feedback environment quantum erasure which path three paths eraser coherence channel ancilla assisted
17 site:arxiv.org norm sum of three magnetic translation operators triangular lattice Harper Hofstadter pi flux Weyl operators honeycomb irrational norm 1+U+V
18 site:arxiv.org assisting partial environment dephasing restoration qutrit unitary random environment access distinguishability phase erasing which way information qudits necessary sufficient unitary channels
19 site:arxiv.org optimal uncertainty unitary operators operators Hofstadter norm Weyl phase rotation algebra norm estimates Harper almost Mathieu anticommuting Kraus
~~~
