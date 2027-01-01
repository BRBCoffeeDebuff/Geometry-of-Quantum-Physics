# 74V · Can least motion and a local response to cuts select the same path for one transported marker?

1 January 2027 UTC · [Source e62c322a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/e62c322a43eace33f6861d130ed28c0c16b38ed9) · [Plan](../RESEARCH_PLAN.md)

## Prior work

* A wave in every arm with one corpuscle is established prior. [Bła­siak, Eq. (12)](https://arxiv.org/pdf/1701.02552#page=3), [Phys. Rev. A 98](https://doi.org/10.1103/PhysRevA.98.012118), gives local beam-splitter routing for a single particle. See [2025 follow-up, p. 3](https://arxiv.org/pdf/2404.17339#page=3) and [journal](https://doi.org/10.1038/s41534-025-01086-x) for the scope with more particles. No claim to this escape from the [shutter restriction](shutter.md).
* [Dürr et al., §5, Eqs. (87), (95)–(96)](https://arxiv.org/pdf/quant-ph/0303056#page=38), [Commun. Math. Phys.](https://doi.org/10.1007/s00220-004-1242-0), explicitly separate equivariance from the stronger standard-current property and already minimize jump rates given that current. Their [process additivity, p. 7](https://arxiv.org/pdf/quant-ph/0407116#page=7), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/4/R01), can construct a rule link by link. [Gluza & Kosek, Eqs. (20)–(21)](https://arxiv.org/pdf/1606.02883#page=4), [Found. Phys.](https://doi.org/10.1007/s10701-016-0026-7), minimize a discrete expected action over couplings. Here distance is explicitly the number of graph links traversed. It has no dimensions of physical action.
* [Schumacher et al., Eq. (7) and final discussion](https://arxiv.org/pdf/1607.01331#page=2), preprint consulted, give the finite Hamiltonian current and its nonuniqueness from continuity alone. [Discrete time flows](https://doi.org/10.1103/PhysRevA.103.042220) also require support and outgoing mass conditions. [Killi & Paramekanti, p. 1](https://arxiv.org/pdf/1204.5184#page=1), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.85.061606), already convert steady currents into density changes by a quench. A cut does not measure an undisturbed particle trajectory.
* Remaining question concerns finite spatial reach of the **instantaneous net flow rule**, allowed changes to Hamiltonian links, and cycle length. Compare preservation of every one-time distribution with preserving the current. Searched pilot-wave models, network transport, later uniqueness arguments, detector models and classical graph locality. Selected public texts and indexes only. No claim of priority.

## Register the comparison

1. Finite simple Hermitian network with arbitrary initially normalized complex amplitudes, pair couplings that can be removed, one occupied location distributed as squared modulus at every time and jumps only on live links. Compare minimizing expected infinitesimal link crossings with a fixed current, versus only prescribed instantaneous population changes. Ask if invariance under distant cuts forces a difference on sufficiently long cycles. Include trees, zero amplitudes, loops of both senses, short cycles, altered basis and explicitly nonlocal control.
2. Check continuity by exact matrix exponentials and derivative refinement. Use linear programs on random graphs, compare graph cuts by independent exhaustive examination of small graphs, test a stationary ring and a suddenly opened path, and simulate marker trajectories independently of final targets. Seed 74022, analytic tolerances $10^{-8}$ for flow optimizations, .007 on population Monte Carlo with at least 100,000 samples. Keep hidden hop counts separate from observations.
3. One prospective **wave** comparison, four sites $0,1,2,3$, links $-g$ with $g>0$, unit initial vector with phases advancing by $\pm\pi/2$. Cut 3–0 at launch. At $gt=.25$ compare total population on sites 2 and 3 between opposite phases. Use 4,096 independent launches of one excitation per sign, one-sided Hoeffding .001 with .005 absolute bias per rate, and 20,000 synthetic experiments, a phase-blind reference and finite detection efficiency. Check the intact ring. No inference of hidden paths from the cut alone. All other variants diagnostic.

## Search log

~~~text
Bell minimal jump process quantum currents finite graph minimum expected number jumps Bohmian stochastic mechanics equivariant standard current Durr Georgii Tumulka
Bell processes quantum lattice graph minimizing expected number jumps equivariant probability current minimality entropy discrete time minimal trajectories transition probabilities
quantum stochastic jump process minimum number jumps total variation graph optimal transport Bell currents circulation equivariance network
discrete time Bell beable process quantum computing hidden variables minimum transport Schrödinger bridge Aaronson flow theory indifference symmetry
Bohmian photon beam splitter interferometer detector empty wave particle trajectory David Bohm Dewdney photon Mach Zehnder energy Bell processes
quantum graphs Bell jump processes quantum network optical beamsplitter photon trajectory count absorption discrete time quantum walks pilot wave
local hidden variable simulation single photon linear optics circuit classical pilot wave one particle marker wave empty paths interferometer no cloning Blasiak
classical model single particle interferometer locality pilot wave ontological model optical circuits efficient exact simulation marker local update phase beam splitters no go
classical field plus particle models single photon interferometers local hidden variable simulation simple pilot wave discrete modes known single photon detector models 2026
discrete time quantum jump process quantum Markov chain hidden variables optimal mass transport least action Hamiltonian Fock Bell process photons Markov minimal trajectory
site:arxiv.org Blasiak single particle toy model linear optical interferometer hidden state classically locality detector marker hidden interactions wave
site:arxiv.org 2026 QR Bell jump process minimality finite lattice equivariant minimum activity quantum transport Bohm stochastic
minimum expected jumps graph probability current cycle optimal transport quantum speed limits Bell beable L1 flow minimal stochastic process
Bell jump process single particle Markov arrival distribution irreversible detector absorbing channels any times local optical network
quantum probability current graph uniqueness locality divergence ambiguity currents lattice Hamiltonian current equations uniqueness cut graph Bell current
uniqueness probability current locality nearest neighbor edges Hamiltonian additivity discrete graph divergence free quantum current ambiguity circulation tight binding
probability current discrete quantum systems uniqueness divergence free cycle currents lattice edges Schumacher Westmoreland Bell additivity graph
quantum probability current finite lattice definition local Schrödinger dynamics decomposition uniqueness probability flow finite hidden processes arbitrary loops
site:arxiv.org Bell jump process minimality "divergence-free" current graph uniqueness equivariance locality freedom
site:arxiv.org "Pilot-Wave Quantum Theory" discrete principle least action optimal transport equivariant quantum current
site:arxiv.org local algorithm graph circulation impossible minimum cost flow ring cycle anonymous locality lower bound current shortest
probability flows quantum walks Hamiltonian graph locality unique flows equivariance transport shortest path ongoing persistent currents cycle angular momentum
"probability current" Schumacher Westmoreland uniquely determine currents antisymmetry graph local axioms uniqueness 2025 2026
"probability current and thermodynamics" discrete system ambiguity "uniqueness" thermal open information current Hamiltonian Schumacher
Bell "standard-current" property minimal quantum jumps non uniqueness cycles 2005 Durr Section 5
"Probability current" lattice uniqueness axiom breaking link distant cut Hamiltonian graph wavefunction
"probability current" "uniqueness" tight binding graph circulation arbitrary state nearest neighbor discrete Hamiltonian gauge invariance
measurement persistent current optical synthetic ring short time quench turning off one bond current tomography local currents cold atoms currents isolated links
"Pilot-wave quantum theory" optimal transport discrete contemporary follow-up lattice Bell minimal transition stochastic trajectories 2026
Blaśiak single particles local model 2026 stochastic hidden variable wave particle subsequent interference critique physical energy transfer
"Probability current and thermodynamics of open quantum systems" DOI Physical review
"Local Probability Conservation in Discrete Time Quantum Walks" DOI  Bell probability flow network
Bohmian local "additivity" Hamiltonian currents minimal jump processes uniqueness quantum probability current process additivity Dürr 2005 lattice locality equation
~~~
