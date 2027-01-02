# 89I · How much can a finite energy supply hide in a whole-step phase scan?

2 January 2027 UTC · [Source 5759e811](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5759e8110c5cbe7351442f953737f46eb7847214) · [Plan](../RESEARCH_PLAN.md)

## Question before calculation

Close the [89H](delaywork.md) balance using a fixed isometry that conserves total energy, a signal with d consecutive energies and an independent supply with support on N consecutive levels of the same unit spacing. Give the outgoing supply enough additional lower levels, including half steps. Charge the initially occupied bandwidth, not the total size of the apparatus. Keep exact phase scans and separate sequential measurements. Can a coherent supply realize the earlier missed fraction? Compare a stationary source, partial dephasing, and a phase-locked product. Check sharp large-N behavior for fixed, possibly nonuniform signal weights without a smoothness restriction on competing supply distributions. Test a correlated input as a deliberate violation.

## Existing results

* [Bartlett, Rudolph and Spekkens, Eq. (2.14)](https://doi.org/10.1103/RevModPhys.79.555) and [82U](referenceprice.md) resolve total excitation sectors with a finite phase reference. [69E](supplyphase.md) follows shifted supply states. [76O](swapsupply.md) shows why independence matters. [89H](delaywork.md) gives the zero-response subspace argument. [Castellano et al., Thm. 3](https://arxiv.org/pdf/2506.11855#page=11), preprint version, address the energy requirements for qubit gates. Here only one coherent launch and a separate sequential comparison are specified.
* The key overlap is [Zhang and Jennewein, Eq. (13), Thm. 2, Eq. (15) and Appendix C, (C13), (C19)–(C20)](https://arxiv.org/pdf/2501.16670#page=4), [Physical Review Research](https://doi.org/10.1103/bf51-tj3j). For two equally populated inputs check for exactly their adjacent harmonic-mean objective up to normalization. Their application is telescopic phase information with local photon number restrictions. They give a finite cosine bound and a sharper asymptotic comparison under a smoothness qualification. Their total-photon index gives one more possible ladder position than its numerical value. Credit their sine profile and binary asymptotic target to prior work. Compare the [fixed-photon expression](https://arxiv.org/pdf/2501.16670#page=14) directly, using their v3 numbering.
* Search included finite phase references, energy-conserving work, optimal measurement, triangular discrimination, additive noise and conditional purity. Check if a smoothness-free proof extends to arbitrary fixed d, or if rough competitors upset the constant. No priority claim. Public versions, selected references and follow-ups only.

## Independent comparisons

Construct the energy-conserving maps by sectors on joint signal and supply configurations and propagate direct phase scans. Compare sequential changes with a scalar calculation within $10^{-10}$, including d=2,3 and held-out nonuniform weights. Check the zero condition on the whole scan, supply balance on individual supported transitions, complete dephasing, independent vs correlated starts and one case of partial phase loss. Compare uniform, squared-sine, rough and numerically optimized supply populations. Require a supporting-plane certificate of the finite optimization within $10^{-6}$ where claimed. Refine size separately from optimization tolerance. Include a registered binary comparison with d=2, N=4, a full-turn warning, fixed versus independently scrambled supply, noise budget and a single decision threshold. The finite size sweep contains no statistical trials.

## Search log

~~~text
site:arxiv.org optimal coherence reference frame finite phase reference number superselection gate discrimination success harmonic mean conditional entropy triangular discrimination sine state ladder
site:arxiv.org conservation law finite battery coherence exact bound optimal sine state resource implementing qubit gate translation energy eigenstates Ozawa WAY
site:arxiv.org quantum state discrimination under conservation laws finite phase reference probabilistic unambiguous exclusion unambiguous discrimination harmonic mean reference frame
site:arxiv.org unambiguous state discrimination finite phase reference number superselection harmonic mean quantum optics two orthogonal states inconclusive asymmetric filtering
site:arxiv.org "superselection" unambiguous comparison quantum states coherent states phase reference finite reservoir energy conserved unitary
site:arxiv.org energy preserving operation interference coherence reference energy constrained verification measurement project fermion phase reference accessible Fisher information relative phase harmonic mean incoherent
site:arxiv.org optimal reference frame phase Fisher information finite energy reservoir resource theory coherence reference states relative phase quantum metrology U(1) dephased harmonic mean
site:arxiv.org quantum phase estimation reference frame noise superselection two-mode phase Fisher information sum of harmonic means reference optimization finite size number distribution
site:arxiv.org relative entropy of coherence loss projective measurement phase reference quantum Fisher information conditional variance relative phase superselection single photon energy
site:arxiv.org optimal phase reference measuring coherence of single photon finite photon number reference quantum Fisher information optical interferometry no shared phase reference
site:arxiv.org transfer statistics Kirkwood Dirac energy conserving battery coherences two point measurement energy conservation quantum work reference frames initial battery coherence bound
site:arxiv.org "energy conservation" Kirkwood Dirac quasiprobability hidden coherence work exchange energy probabilities counting reference phase heat coherence
site:arxiv.org "battery" "phase" full counting statistics energy transfer quantum heat work explicit weight counting quasi probabilities initial coherences power work
site:arxiv.org reference frame discrimination measurement Wigner Araki Yanase positive phase POVM energy coherence bound finite ancillary pure output contrast
site:arxiv.org minimization "triangular discrimination" probability distribution discrete translation finite interval one step shift eigenvalues sine profile
site:arxiv.org "harmonic mean" "reference" "photon number" quantum Fisher information neighboring probabilities optimal entanglement telescope
site:arxiv.org hidden coherence "reference" optimal states quantum control finite energy conservation sine law discrimination exact finite pulse number optimal battery
site:arxiv.org "telescope" optical superselection quantum Fisher information entanglement quantum telescopy bound optimal ancilla single-photon resource number entanglement-assisted interferometry shared phase
site:arxiv.org "superselection rule" telescopy ancilla fundamental limit quantum Fisher information "sine" optimal amplitude nonlocal phase
site:arxiv.org "quantum telescopy" "optimal" entanglement superselection phase telescope phase reference state bounds local photon number
site:arxiv.org astronomical interferometry "superselection" ancilla photon number variance Fisher information shared reference amplitude ratio telescopes
site:arxiv.org "optimal reference" "superselection" "phase" reference states harmonic mean Fisher measurement probability distribution two modes
site:arxiv.org "harmonic mean" "triangular discrimination" Fisher information finite difference shift exponential family
site:arxiv.org telescopes entanglement optimal ancilla optimal KLM photon number linear optics arithmetic harmonic mean teleportation success probability distinguishability phase between paths
site:arxiv.org "neighboring" reference state quantum Fisher information single photon two site remote interferometry optimal ancilla harmonic mean dual rail
site:arxiv.org "conditional variance" phase reference quantum Fisher information reference-frame free measurements optimal consecutive number coherences
site:arxiv.org "sine state" "battery" energy quantum control optimal ergotropy qubit coherence bounds physical energy charging bounded variance
site:arxiv.org energy conserving quantum work measurement coherence two energy eigenstates initial coherences joint total energy block gap transfer resource
site:arxiv.org quantum channel verification "coherence" finite phase references state discrimination unambiguous filtering channel resource cost reference usage number variance
site:arxiv.org "two-point measurement" "battery" quantum work coherence outside energy distribution classical work probability interference measuring reference
site:arxiv.org Fisher information quantum battery variance coherence cost gate simulation tight budget resources energy conservative implementation qubits sine state minimum
site:arxiv.org probability measure "triangular discrimination" shifted distribution exact minimizer harmonic neighbor terms sine asymptotic positive probability shift lattice
site:arxiv.org finite lattice Fisher information shift probability weights minimize path graph discrete Cramér Rao inequality sine profile conditional
site:arxiv.org conditional purity two independent discrete random variables given sum minimum average purity uniform optimal privacy additive noise posterior collision entropy
"Criteria for optimal entanglement-assisted" "Zhang" "Jennewein" follow up phase telescopy upper bound ancilla KLM exact asymptotic ratio
site:arxiv.org "optimal" "telescopy" "Zhang" h optimal bound KLM entangled phase superselection rule tight 2026 finite N
site:arxiv.org "quantum telescopy" "superselection" ancilla optimal protocols optimality bound Fisher asymptotic 2026 optimal bound photon
site:arxiv.org "QFI ratio" "long baseline" optimal entangled "KLM" superselection reference precision ancilla 2026
site:arxiv.org criteria telescopy information entanglement-assisted distributed interferometry KLM local quantum Fisher photon ancilla multi photon telescope optimality asymptotic
site:arxiv.org Fisher information addition convolution discrete quantum dephasing additive noise posterior space optimal privacy chi square estimating probability under support constraints
site:arxiv.org minimizing Fisher information over finite length interval compact support density sine squared privacy optimal asymptotic
site:arxiv.org shift experiment Gibbs Cauchy triangular discrimination Jensen Shanon local privacy finite discrete additive noise optimal Fisher-information constrained support variational principle
site:arxiv.org minimizing Chi-squared mutual information discrete bounded random noise input alphabet privacy convolution additive finite support worst-case
"Criteria for optimal entanglement-assisted long baseline telescopy" supplement "smooth" equation 15 phase bound arxiv 2026 citations ratio
"Zhang" "Jennewein" "QFI ratio" "smooth" KLM bound ancilla phase interferometry 2026 tight result resource telescopy
site:arxiv.org quantum telescopy optimal ancilla superselection quantum Fisher information resource costs nonlocal exact KLM 2026 Jennewein entanglement interferometry upper bound C19
site:arxiv.org "phase reference" "finite" "Fisher" total energy sampled conditional posterior sequential qudit shift quantum resource asymptotic sine state
site:arxiv.org Jeffreys dispersion triangular harmonic sum shift minimization Fisher information compact interval asymptotic variational Bernoulli smooth prior Bayesian distinguishability maximizing conditional variance
site:arxiv.org discrete probability optimal summation noise maximize posterior variance minimal Fisher information constrained support distribution eigenfunction cosine squared additive noise privacy loss
site:arxiv.org optimizing entropy of difference and conditional distribution uniform lattice compact intervals prior finite Fisher asymptotic sine law entanglement superselection
site:arxiv.org battery coherence optimal cost "sine" "energy-conserving" operation angular precision localization sharp expected energy unitaries
~~~
