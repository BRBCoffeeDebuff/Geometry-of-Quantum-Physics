# 68X · Can the outgoing pair reveal degeneracy in an equilibrium memory?

31 December 2026 UTC · [Source 71a36b8a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/71a36b8a3df46217840039c95e35d8d277d812b3) · [Plan](../RESEARCH_PLAN.md)

## Claim to screen

Keep two equal-energy routes and an initially Gibbs memory. Each pulse applies one of two fixed conditional unitaries conserving memory energy. First price joint purity by energy sectors. Then use a single pair of outgoing balanced pulses, measuring its antisymmetric component. Seek an exact maximum from the multiplicities and occupations of the energy levels. Ask what this says about a private record and what disappears when the contact changes with time.

## Prior work

* [Lie and Jeong, (18), Theorem 4](https://arxiv.org/pdf/2206.11469#page=8), [PRA](https://doi.org/10.1103/PhysRevA.107.042430), supply the catalytic Rényi entropy. At order two the relevant purity sum is already present for the eigenspaces of a catalyst. Distinguish degeneracies in the conserved Hamiltonian at infinite temperature. [Roszak and Cywiński](https://arxiv.org/pdf/1506.05729#page=4), [PRA](https://doi.org/10.1103/PhysRevA.92.032310), treat commuting initial environments under dephasing. [Spin echo, Eqs. (7), (12)–(13)](https://arxiv.org/pdf/2007.02656#page=3), [PRA](https://doi.org/10.1103/PhysRevA.103.032208), and the [prior order study](twoloops-protocol.md) already relate an echo or a difference port to noncommuting unitaries.
* [Navascués and Vértesi, Eqs. (4)–(5)](https://arxiv.org/pdf/1509.04507#page=4), [Quantum](https://doi.org/10.22331/q-2018-01-31-50), show that testing output states against matrix identities can bound the size of a common hidden matrix. The degree-two antisymmetric projection detects failure of a scalar identity. [Kaiser, Eqs. (10)–(12)](https://arxiv.org/pdf/math-ph/0609082#page=3), [J. Phys. A](https://doi.org/10.1088/0305-4470/39/49/013), already gives the normalized trace figure of the special unitary group. Search covered multiplicities, commutator extrema, later dephasing and memory work. Indexed versions only. The remaining comparison combines these known ingredients for an energy-conserving stationary contact, including attainability, singly invisible cases and aggregate weight. No priority inference.

## Design

Single block, single antisymmetric outcome. Compare isolated doublets against devices whose populated eigenspaces are all single or triple. Use trace and determinant, check higher odd degeneracies separately, and allow arbitrary coupling within each sector. Try clock and shift matrices. Include a temperature scan at fixed block matrices and check the sector purity bound for complete strings. Attack by a change between uses and by added storage. Compare ordinary stationary phase averaging and coherent controlled evolution. Test random unitaries, common basis changes, explicit propagation, an independent eigenphase search and a broken nonstationary control. Seed 68024, $10^{-9}$ algebra, five standard errors for simulations. Absolute endpoint bias at most .015, .001 risks, midpoint of ideal extremes and size fixed before sampling, all losses retained.

## Search log

~~~text
site:arxiv.org "dephasing" "catalytic" energy conservation degenerate eigenspaces randomness cost catalyst Lie Jeong sector entropy
site:arxiv.org thermal operations dephasing mixed thermal catalyst phase damping Hamiltonian degeneracy pure dephasing controlled unitary commutes bath thermal equilibrium environment cannot record
site:arxiv.org pure dephasing environment qubit entanglement which path information commutes conditional unitary Roszak equilibrium non-entangling
site:arxiv.org non-entangling phase damping environmental records environment initially thermal commuting with interaction quantum Darwinism no records correlations
site:arxiv.org thermal bath witness noncommuting interactions swap commutator trace probe qubit stationary dephasing noise spectroscopy quantum witness echo infinite temperature
site:arxiv.org dimension witness for matrix product states bond dimension polynomial identities Navascues Vertesi uniform matrix product operators local Hamiltonian commutator measurements
site:arxiv.org "antisymmetric" "dimension" witness uniform matrix product states bond dimension polynomial matrix two qubits swap projector
site:arxiv.org "dephasing" channel "catalytic" Lie Jeong entropy H-min H2 eigenspace multiplicity catalytic Renyi
site:arxiv.org equilibrium records objectivity quantum Darwinism thermal environment energy conservation no-go measurement controlled unitary degeneracy
site:arxiv.org swap measurement temporal correlations qubit environment commutator stationarity antisymmetric two output witness quantum noise
site:arxiv.org thermal catalyst coherence dephasing controlled unitary commutant energy-conserving "dephasing" 2026
"minimum" "real part of trace" SU(n) odd cos pi/n unitary unimodular special unitary group trace commutator distance identity
"maximum" "Frobenius" "commutator" odd unitary matrices determinant one unitary matrices anticommutator minimum norm
"trace figure" SU(n) hypocycloid odd minimum trace n-th roots Kaiser arxiv
site:arxiv.org det 1 maximal commutator anti commutation odd dimension unitary clock shift quantum torus Frobenius
site:arxiv.org "antisymmetric" qubit "commutator" memory witness matrix product states 2 local projector polynomial identities dimension quantum process
site:arxiv.org "two photons" "commutator" memory quantum switch noncommuting unitary gates temporal output interference
site:arxiv.org swap witness noncommuting environment pure dephasing classical noise quantum environment controls qubit commuting conditional evolution temporal correlations
site:arxiv.org "classical noise" "pure dephasing" quantum environment witness conditional commutator unitary control Roszak 2025 2026
"Bond dimension witnesses and the structure of homogeneous matrix product states" published DOI  Navascués
site:arxiv.org "Schatten" "commutator" normalized trace minimum "SU(n)" Kaiser trace finite dimensions determinant
site:arxiv.org "maximum" "unitary commutator" anticommuting odd dimension trace special unitary trace figure
site:arxiv.org "quantum switch" "odd" dimension maximum advantage commuting anticommuting unitary qudit Weyl
site:arxiv.org "pure dephasing" "echo" "commutator" bias stationary repeated memory probe temperature 2026 spin
site:arxiv.org "bond dimension" witness symmetry thermal memory sector degeneracy local commutator matrix product states repeated quantum channel 2026
~~~
