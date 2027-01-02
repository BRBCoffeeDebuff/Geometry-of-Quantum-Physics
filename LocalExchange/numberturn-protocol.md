# 85Q · How much linear phase coupling is needed for the optimal early response?

2 January 2027 UTC · [Source cb699570](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/cb699570ca336db60b8771308ab864a23367f16e) · [Plan](../RESEARCH_PLAN.md)

## Claim to challenge

Try to implement the [85P](saturation.md) optimal early answer with a finite probe coupled to the conserved occupation $j$ by $H_0(t)+jB(t)$, in angular-frequency units. Count integrated spectral width of $B$ and allow arbitrary prescribed axes. Is there a sharp width for exact response on all nonnegative integers? Separate arbitrary measurable controls, a finite number of constant-axis pushes with free rotations, and a finite occupation promise. Can an engineered phase rule also produce the unit of action or actual answer?

## Closest results

* The [38O width argument](../OpticalStates/pulses-proof.md) already covers continuous quadrature and rotating axes. [Górecki et al., Eq. (4)](https://arxiv.org/pdf/1907.05428#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.124.030501), bound the bandwidth of amplitudes between queries. [Carlson's theorem, half-plane form](https://mathworld.wolfram.com/CarlsonsTheorem.html) gives uniqueness from the nonnegative integers below type $\pi$. These mathematical results are prior work.
* [Heeres et al., Eq. (1)](https://arxiv.org/pdf/1503.01496#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.115.137002), use the dispersive coupling and identify higher-order corrections. [Zeytinoğlu, generalized parity definition p. 1 and Eq. (3), time discussion p. 3](https://arxiv.org/pdf/2409.05186#page=3), [PR Research](https://doi.org/10.1103/xsgf-txnq), targets a residue class with nearly constant duration under rapid controls. This is the closest physical comparison. [Majumdar et al., §IV C–D](https://arxiv.org/pdf/2606.26085#page=9), preprint, use Jaynes–Cummings dynamics for selected Fock states.
* [Motlagh & Wiebe, Theorems 3–4, Corollary 5](https://arxiv.org/pdf/2308.01501#page=6), [PRX Quantum](https://doi.org/10.1103/PRXQuantum.5.020368), and [Taherpour, Sadeghi & Giannakis, Theorem 1](https://arxiv.org/pdf/2611.10146#page=2), preprint, supply the finite polynomial synthesis and exact single-bit response class via spectral factorization. These include the finite response construction once a bounded polynomial is supplied. The remaining question concerns a nonperiodic response on an infinite one-sided lattice at fixed integrated width with a fixed probe dimension. Inspected selected versions and follow-ups via the queries below. No priority inference.

## Registered comparisons

Use the rounded 85O probabilities (.16775,.44625,1,…) and hold out a second profile, including more than two nontrivial entries. Use increasing periods from 3 through at least 12. Propagate the actual probe through each push, compare against an independent Fourier construction on integers and between them (maximum probability discrepancy below $10^{-7}$), and expose the first wrap. Break one phase calibration by 1%. Score achieved early and late contrasts separately with the 85N model. An alias at an untested photon number refutes exact implementation by that pulse train. Seek a sharp analytic bound without treating grid convergence as a proof. Classical coherent two-component waves have the same normalized power law for a prescribed input number. They would require a separate source of that number and a discrete readout.

## Search log

~~~text
site:arxiv.org "Carlson's theorem" quantum control dispersive photon number selective operations sampling bandwidth
site:arxiv.org quantum signal processing bosonic photon number selective qubit modulo detection dispersive cavity photon number independent time
site:arxiv.org time optimal photon number selective qubit pulse speed limit dispersive readout discrimination Ramsey SNAP gate time selectivity
site:arxiv.org quantum signal processing continuous time signal processing control exponential type bandwidth entire functions Hamiltonian discrimination frequency
site:arxiv.org minimum time quantum control photon number selective exact gates number selective qubit rotations dispersive 2π
site:arxiv.org entire function Carlson theorem exponential type positive integers zeros holomorphic proof
site:arxiv.org time optimal phase estimation exactly distinguish eigenvalues equally spaced bandlimited query lower bound Fourier discrimination
site:arxiv.org quantum control simultaneous infinite ensemble exact control lattice points Bloch equation continuous detuning pulse selective design inverse scattering
"selective" "number" photon cavity qubit quantum signal processing "modulo" Dicke states RQSP generalized parity
"continuous quantum signal processing" QSP continuous signal processing entire functions analytic Hamiltonian bandlimited scattering
"Carlson's theorem" nonnegative integers exponential type pi zeros sharp theorem arxiv Pila
"number-selective" photon "quantum speed limit" pulses SNAP control qubit time 2π chi number selectivity
site:arxiv.org "Generalized Quantum Signal Processing" arbitrary polynomial bounded unit circle theorem
site:arxiv.org "bandwidth" "continuous" phase estimation frequencies support adaptive query Pi-corrected Heisenberg limit Górecki
"quantum signal processing" "photon number" infinite cutoff selective operations implementation finite selective rotations 2026
"photon number" "quantum signal processing" Ramsey photon number resolution counting modular survey quantum non demolition arxiv 2026
"Analytic Approach to Quantum Control Using Quantum Signal Processing" number selective dispersive control arxiv
site:arxiv.org "Generalized Parity Measurements" QSP Dicke states photon
site:arxiv.org "Continuous Signal Processing" Hamiltonian Josephson Junction scattering quantum signal processing entire functions
site:arxiv.org "Carlson's theorem" "pi" integer zeros entire right half-plane Carlson Rubel Waldschmidt
site:arxiv.org "photon number" number selective pulses QSP SNAP non demolition "dispersive" mod
site:arxiv.org "π-Corrected Heisenberg Limit" spectral range adaptive frequency bandwidth metrology
"Generalized Parity Measurements" QSP exact "photon" quantum signal processing generalized measurement roots of unity
site:arxiv.org quantum signal processing exact "roots of unity" interpolation phase discrimination arbitrary function Fejer kernel QSP ancilla
site:arxiv.org "continuous" "quantum signal processing" allowable continuous limit control qubits time ordered ensemble detuning
"quantum signal processing" "Fejér" phase estimation measurement arbitrary discrete points response probabilities
site:arxiv.org "quantum signal processing" any function on integers discrete phase measurement interpolation ancilla exact generalized parity
site:arxiv.org continuous quantum signal processing exact pulse design nonlinear Fourier transform entire functions lattice
"Generalized quantum signal processing" Motlagh DOI theorem 2024
~~~
