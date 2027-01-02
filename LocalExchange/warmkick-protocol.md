# 85D · Does a quantum equilibrium array keep visible evidence of a single unknown local pulse?

2 January 2027 UTC · [Source fa977113](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/fa97711321597cf5d72d2f2dad5f94e7431e5d74) · [Plan](../RESEARCH_PLAN.md)

## Prior result and narrower question

* [Lajos Diósi, AIP Conf. Proc. 1469, 16 (2012)](https://doi.org/10.1063/1.4746057), [public version, Eqs. (9)–(19)](https://arxiv.org/pdf/0711.2822#page=3). Exactly the translated-kick question in a translation invariant reservoir, with vanishing relative entropy as objective. Credit the proposal and entropy identity to this work. The public proof calls steps after (16) heuristic. In particular finite real-time speed alone does not give exact commutation at (17), or cancellation inside (18) for a noncommuting Hamiltonian. The journal abstract claims the result. Full published text behind purchase, differences unknown. [Csiszár, Hiai & Petz, Thms. 1–2](https://arxiv.org/pdf/0704.0046#page=3) prove the product case as in [85C](oneflip-protocol.md). Searched these papers, references, later citations and neighboring questions. No priority claim.
* [Bouch, Main Theorem](https://arxiv.org/pdf/1011.1875#page=2), preprint, warns against unbounded imaginary-time continuation on 2D spin lattices. Use [Nachtergaele, Sims & Young, Thm. 3.1](https://arxiv.org/pdf/1810.02428#page=20), [published](https://doi.org/10.1063/1.5095769), for real-time tails. [Chen, Kastoryano & Gilyén, §1, Eqs. (1.3)–(1.4) and Fig. 2](https://arxiv.org/pdf/2311.09207#page=3) use Gaussian filtering and quasi-local jumps to construct a thermal sampler. Here no field is actually filtered or relaxed. Seek a bound on a measurable post-kick event for the unaltered experiment.
* First test trace distance, separately from entropy. Finite spin lattices of fixed dimension, finite range bounded interactions, bounded local contact size, fixed positive temperature, arbitrary mixing and spatial disorder, site sampled independently of the state with known weights. No earlier snapshot or address. Use a local unitary. Allow any subsequent common instrument. Seek a size-dependent estimate vanishing as inverse participation of the weights grows. A gap, spatial clustering or lower bound on the global smallest probability would weaken the claim.

## Checks fixed before calculation

Compare full diagonalization, direct matrix exponential on small arrays and commuting spin pushes. Sweep periodic transverse Ising rings of 4–8 sites including zero field, noncommuting field .7 and held-out disordered fields plus a tilted pulse. Use energy units of the bond coupling, inverse temperature .45, cold control 1.2 on small rings. Verify trace distances, an explicit optimal event, locality and smoothing identities and finite error inequalities to $10^{-8}$ on well-conditioned matrices. Try to falsify exact cancellation of the distant inner products from 85C. Compare a known site and a zero-temperature pure ready array. Size trends in small rings are checks only. Set a single precision test for a fixed measurement. If a trace estimate survives, check separately if it implies Diósi's entropy statement with these hypotheses.

## Search log

~~~text
quantum interacting Gibbs states average over translations one local unitary perturbation entropy increase Diósi Csiszar quantum reservoirs thermal equilibrium finite volume scattering
Diosi thermodynamic entropy increase averaged translations quantum spin lattice local perturbations passive states KMS scattering entropy trace distance
single random local unitary error detection unknown location noncommuting Gibbs states local perturbation concentration entropy increase thermal quantum state
site:arxiv.org local perturbation translations equilibrium trace norm Gibbs states KMS locality quantum detect defect delocalized local excitation
site:arxiv.org thermodynamic cost local unitary "random" spin chains translation relative entropy Diósi Hiai Petz ergodic states
quantum many body GNS macroscopic indistinguishability local excitation finite temperature norm spatial translations return to equilibrium trace norm
averaging local perturbations Gibbs quantum lattice KMS "trace distance" local quenches translated mixtures Diósi relative entropy thermodynamic limit spin systems
site:arxiv.org Liouvillian spectral filtering Gaussian time smearing Lieb Robinson quasi local thermal operators KMS Gibbs sampler high frequencies local operators commutators
site:arxiv.org operator spreading imaginary time local perturbation arbitrary temperatures local approximation high frequency spectral cut-off energy transitions local lattice Hamiltonian
site:arxiv.org detectable local quantum errors thermal Gibbs states impossibility testing random local unitaries single spin sample unknown perturbation variance
"Diósi" "friction" "thermodynamic entropy" frame averaging reservoir infinite perturbation local average
"Csiszár" "Petz" "friction" quantum thermalization single molecule entropy Diósi interacting reservoir generalization translated
"entropy production" "frame averaging" reservoir quantum Diósi lattice spatial translations
"Entropy of a randomly" Petz generalization quantum ergodic Diósi
site:arxiv.org quantum Gibbs local smearing Gaussian filter KMS detailed balance local Lindbladian Chen Kastoryano Gilyén exact
site:arxiv.org "local operators" "energy distribution" Hamiltonian Arad Kuwahara Landau energy transitions Theorem 2.1
site:arxiv.org "local perturbations" "imaginary time" high temperature Araki Bouch complex time lattice spin locality examples
site:arxiv.org time quasi-locality Gaussian filter Lieb Robinson bound commutator finite range quantum lattice Nachtergaele Theorem
site:arxiv.org "local perturbations" "average" "thermalization" typicality translation invariance local perturbations large environments trace norm relative entropy scattering
"Thermodynamic and quantum entropy gain of frame averaging" proof validity conjecture translation interacting gas reservoir Diósi Hiai
"frame averaging" "Diósi" proving translated perturbations quantum entropy gain lattice 2012 proof thermodynamic limit
"entropy gain" "Diósi" interactions shift ergodic mixtures relative entropy generalizing limiting Petz friction proof conjecture
"10.1063/1.4746057" quantum entropy thermodynamics Petz
site:arxiv.org proof "frame averaging" quantum entropy gain spin chain interacting Diòsi finite temperature shift
site:arxiv.org Nussbaum Szkola distributions trace distance relative entropy continuity bound higher moments Powers Stormer quantum relative entropy
site:arxiv.org Petz Renyi divergence joint convexity 1 alpha <= 2 Powers Stormer inequality Hellinger trace distance quantum distributions
"local perturbations" quantum spin systems "relative entropy" perturbed KMS Diósi frame entropy gain proof 2025 2026
quantum local observables Bouch complex-time singularities bounds dynamics lattice animals theorem imaginary time finite volume
site:arxiv.org "energy distribution" "locally" Arad Kuwahara Landau locality energy distribution
site:arxiv.org "Powers–Størmer" "Petz" relative entropy bound trace distance quantum Hellinger divergence theorem
~~~
