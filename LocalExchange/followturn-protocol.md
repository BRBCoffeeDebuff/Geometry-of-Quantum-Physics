# 75A · Can changing the distant drive force a hidden switch while leaving the whole final pair unchanged?

1 January 2027 UTC · [Source 3acf181d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3acf181d29cd58e80e84807c2f4796ba0a755b21) · [Plan](../RESEARCH_PLAN.md)

## Scope and screen

Replace the stable input law of [74Z](fairmemory.md) by a pair of independently driven two-state arms, initially maximally entangled. Keep the local pulse identical. Let the other laboratory turn with it, or wait and complete its turn later. Test the hidden parity under support and population assumptions and the entire local timing law for standard minimal jumps. Ask whether a fixed local observer can read any of it while leaving the same path and no unconditional dependence on the distant program. Include a physical parity meter and the cost of its intermediate interaction.

* [Helling, §§3–5](https://arxiv.org/pdf/1902.03752#page=7), 2019 preprint, already uses motion versus rest in entangled continuous positions and the effect of registering that motion to constrain observability. [Dürr, Goldstein & Zanghì, §11](https://arxiv.org/pdf/quant-ph/0308039), [J. Stat. Phys.](https://doi.org/10.1007/BF01049004), derive absolute uncertainty in Bohmian equilibrium. [Colbeck & Renner](https://doi.org/10.1038/ncomms1416) address improved predictions of measurement outcomes under additional assumptions. [Gisin, Eq. (10), Fig. 4](https://arxiv.org/pdf/1509.00767#page=3) and [earlier experiments on steering trajectories](https://doi.org/10.1364/OE.25.014463) require careful separation of a history from actual records. The general incompatibility of accessible hidden information and no signaling has extensive prior work.
* [Dürr et al., Eqs. (87), (95)–(96)](https://arxiv.org/pdf/quant-ph/0303056#page=38) supply the minimal jump law. [Halliwell, Eqs. (4.2)–(4.3)](https://arxiv.org/pdf/1604.01659#page=16), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.94.052131), already studies an ancilla parity measurement with two controlled gates and the distinction between intermediate and terminal disturbance. [Kretschmann et al., Thm. 3](https://arxiv.org/pdf/quant-ph/0605009#page=9), [IEEE Trans. Inf. Theory](https://doi.org/10.1109/TIT.2008.917696), treat the information left in the complementary channel of a recoverable quantum operation.
* [Ransford, Thm. 1.1](https://arxiv.org/pdf/2011.05420), [J. Fourier Anal. Appl.](https://doi.org/10.1007/s00041-019-09679-9), gives the classical Titchmarsh convolution theorem. The possible application here concerns which probability laws can be spanned by varying a stop angle and returning to the same final state. No new convolution theory claimed.
* Searches included later critiques, continuous positions, weak measurement, singlet motion, jumps in configuration space, time records and controlled probes. Selected public texts, preprint versions and index entries only. No priority claim for a discrete illustration. The additional question concerns completeness of these particular physical controls for a multi-pulse path record.

## Test plan

1. Real rotations $R(t)=\exp(-itY/2)$, initial $(00+11)/\sqrt2$ in the product basis. Alice turns from 0 to $\pi$, then rests for the same duration. Bob follows up to an angle $s\in[0,\pi]$, waits and catches up during her rest. No interactions between labs. Repeat with independent choices of $s$. Compare true quantum records with a hypothetical observer of the unperturbed path. Separate a proof from support alone, a result using the minimal Markov current and a case with extra jumps. Check identical final waves, noncommuting changes of basis, clock units, continuity, zero support, loss, and any intermediate disturbance of an actual detector.
2. Independent Fourier or matrix exponentials, direct event simulation and quadrature. Check a full time trace, both simultaneous and staggered controls, inactive links, extra returns, histories of at least two pulses and coarse timing bins. Seed 75001, rate errors below .007 with 120,000 independent histories per major case. Test whether a constant response on a finite grid suffices.
3. Sole prospective contrast. Keep the two local pulses and any pointer fixed. Compare an unconditional local change flag between $s=0$ and $s=\pi$. Reject a faithful nondisturbing parity log with at most .05 per-setting intrinsic error if its lower predicted difference is missed beyond .01 bias per setting and a one-sided .001 Hoeffding margin with 1,024 independent launches per setting. Simulate 20,000 experiments. Keep misses, timing and remote choices independent of report selection. Check a two-control-gate ancilla, an ordinary local random register, and a declared noise model. A control-dependent signal should be treated first as leakage, a model failure or a readout problem.

## Search log

~~~text
Bohm Bell minimal jump process remote unitary dependent hidden trajectories Bell pair co-rotation no signalling unobservability hidden histories
Bohmian nonlocal steering dynamical velocities entangled qubits remote analyzer can freeze motion or influence particle jump path setting access hidden parameters signaling operator instruments no signalling theorem
quantum mechanics absolute uncertainty empirical equivalence undetectable Bohmian trajectories remote choice measurements pointer causal history impossibility hidden variable process path readout
no signalling Born Bell mixed state remote Hamiltonian steer time-dependent dynamics trajectory probes measurement instantaneous hidden state Valentini Gisin moving magnet
Bob choice local trajectory velocity switch signal nonlocal hidden variables protective measurement two qubits deterministic particle flip no signaling undisturbed history correlations
Bohmian two-time position Bell pair measurement inaccessible hidden path record no predictive extensions Gisin Goldstein Tumulka absolute uncertainty 2026
quantum information no information without disturbance no signalling complementary channels extremal unitary preserving entanglement with reference Bell pair exact approximate instrument
no-cloning theorem history Schrödinger pilot-wave quantum trajectory measurement non disturbance Bell nonlocal process tensor unobservability hidden flags
site:arxiv.org equilibrium Bohmian "absolute uncertainty" trajectory hidden measurement strong Markov Bohm Bell jumps observers subsystems
site:arxiv.org simultaneous rotation singlet entangled particles hidden motion empty detector current non locality Bell jump process discrete quantum system
site:arxiv.org nonlocal hidden trajectory moving observers repeated interaction entanglement Bohmian velocity measurement influence experiment steering
site:arxiv.org hidden variables unobservable nature jump processes "empirical" Bell QFT undetectable particle paths
"no signalling" steering arbitrary decompositions trajectory hidden process unitary subquantum measurements unraveling photons entangled detector clicks
remote controlling Bohmian particle motion timing via EPR-Bell pair Stern Gerlach rotation avoid local detection histories
"absolute uncertainty" "trajectory" Bohmian trajectories hidden velocity position knowledge experimental access Cowan Tumulka 2016 unobservable
"empirical" "Bell" Tumulka unmeasurable histories Bohmian mechanics quantum measurements positions no-go argument trajectory local measurement
Bell quantum computer hidden variables Aaronson indifference noncollapsing measurement multiple samples hidden histories query conservation causality no signaling
"measurement" "Bohmian" trajectory inaccessible no signalling remote setting time delays position statistics initial value moving measurement Bell 2026
"Experimental nonlocal steering of Bohmian trajectories" steering wave plate local remotely influence velocity arxiv
"absolute uncertainty" "Bell-type" lattice jump processes hidden variables observation Tumulka measurement impossibility configuration example jumps
"hidden variables" "no signaling" unobservability Pearle local trajectories Valentini Drezet Gisin access positions
site:arxiv.org no measurement of trajectory re-purification quantum pure channel "no information" disturbance complementary constant channel Kretschmann
Volterra integral equation first kind kernel derivatives nonzero diagonal second derivative convolution sine fundamental solution Titchmarsh convolution theorem support injectivity
non-signalling condition quantum channel trajectories hidden process discrimination thermal jump counter continuous measurement entanglement no jump quantum unraveling freedom steering
site:arxiv.org 2026 Bohmian particle trajectories no signaling hidden variable measurement remote control history leaking remote choices two time
site:arxiv.org Colbeck Renner no extension QM improved predictive power alternative proof EPR elements reality inaccessible accessible additional information chained Bell observable histories
"No signalling and unknowable" Gisin Bohmian positions critique correction arbitrary proof 2025 2026
"Knowledge of quantum hidden variables" backwards signaling trajectories 2019 subsequent works Bohmian
Titchmarsh convolution theorem Volterra injectivity short proof site:arxiv.org compact support theorem 1
no signalling Bohmian particle positions unknown better information absolute uncertainty counterexample 2026 Gisin Valentini debate double positions trajectories
"Can" measure Bohmian trajectories particles joint positions decoherence hidden state no-go Cowan Tumulka robust probe theorem
"Bell's jump process" subsystem interaction configurations unobservable path jump rates remote Hamiltonian determination
"Bell" "jump process" nonlocal spins singlet causation path trajectory Hamiltonian arbitrary time signaling positions nonequilibrium
quantum trajectory complementary channel Stinespring information disturbance Kretschmann Schlingemann Werner theorem continuity arxiv
two time correlation measurement two CNOT gates single ancilla temporal parity qubit Leggett Garg non invasive same different time Halliwell ancilla ideal measurement
temporal parity Pauli X two times ancilla measurement coherent retrieval echo no disturbance correlation functions Halliwell alternative jumps weak measurements
quantum circuits temporal measurement of Pauli operator product two CNOT quantum eraser temporal correlators qubit nondemolition
site:arxiv.org Halliwell measurement two time correlation single ancilla controlled not gate ideal negative measurement two-state system history state same different
Bell trajectories quantum eraser two-time pointer hidden path reversible two CNOT parity Bohmian experiment singlet Bob steering
~~~
