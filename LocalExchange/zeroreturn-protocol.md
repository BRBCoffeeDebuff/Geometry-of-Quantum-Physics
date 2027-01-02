# 74L · Can two mean returns bound sharing through an unknown passive reset?

1 January 2027 UTC · [Source 463b8b69](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/463b8b69d271ffd38fac5a0f78a966c3f7bb0f99) · [Plan](../RESEARCH_PLAN.md)

## Small claim and originality

[74K](quarterreturn.md) can mistake attenuation for a split. Take two mean central returns normalized to incident action. Use zero offsets and opposite quarter turns. Allow any shared passive linear reset and common forward loss, even when hidden preparation affects both. Seek a sharp lower limit on the fraction with both branch intensities above a specified floor. Separately ask when those intensities bound the rotor transfers.

* [Van Himbeeck et al., §3.1, Eq. (16), Figs. 4–5 and the derivation after (23)](https://arxiv.org/pdf/1612.06828#page=11), [Quantum 1, 33 (2017)](https://doi.org/10.22331/q-2017-11-18-33), characterize the exact binary probability pairs for two pure states of given overlap and any common effect. Convert their expectation coordinates by $E=2p-1$. This is the closest theorem, including sufficiency. [Fuchs and Caves, Eq. (6)](https://arxiv.org/pdf/quant-ph/9604001#page=3) give the underlying measured overlap inequality. Both are prior. The extra steps here are the three-path geometry, hidden mixtures with a specified frequency of poor transfers, the sharp inversion and its physical interpretation.
* [Gärttner et al., Eq. (4) and the zero-angle purity discussion](https://arxiv.org/pdf/1608.08938#page=2), [Nature Physics](https://doi.org/10.1038/nphys4119), and [Gärttner, Hauke and Rey, Supplement II through Eq. (12)](https://arxiv.org/pdf/1706.01616#page=7), [PRL](https://doi.org/10.1103/PhysRevLett.120.040402), motivate checking the zero setting and the restrictions for decohering echoes. We do not assume either a purity readout or an exact adjoint. [Bertsimas and Popescu, Thms. 2.1–2.2](https://web.mit.edu/~dbertsim/www/papers/ioana/Optimal-inequalities-in-probability-theory-A-convex-optimization-approach-SIAM15.pdf#page=6) give the wider moment optimization setting. [Note 15](../PhaseRouting/FollowUp/audit.md) supplies the conservative torque law. Distinguish damping of an intermediary from damping of a rotor.
* Search included related and later work on echoes, state discrimination, fidelity and mixtures. Selected accessible texts and citation trails only. No priority inference from absence of a direct match.

## Register before calculation

1. Keep the two branch amplitudes identical across settings up to the known phase multipliers, allow subunit norm, let the same positive contraction measure each member of a pair. Compare ordinary passive wave propagation and single-excitation quantum probabilities with vacuum loss. No change to the source ensemble between settings. Include every launched preparation. Use threshold .20 of the incident normalization on both sides with equality a failure. Derive a bound from the two means alone. Seek saturating passive mixtures, also with the settings interchanged. Test arbitrary contractions and independent linear programs. Reject a claimed universal bound for a valid violation above $10^{-8}$ or sharpness for an unattainable pair. Check zero signal, one arm, perfect and incomplete returns. Break setting independence on purpose.
2. Directly integrate both settings for 70/30, duration 8 on 64, 128 and 256 midpoint grids and the duration-32 tie with branch-2 amplitude damping .05 in both legs. Include reset coupling factor .89 and zero. Preserve [74K](quarterreturn-controls.csv) as comparison. Hold the programmed frequencies fixed. Integrate signed forward torque currents and branch losses separately. Check balance to $10^{-8}$, repeat selected runs at tighter solver tolerance, target $10^{-7}$ agreement for the means. Keep the forward losses distinct from unknown reset loss. No backaction on the prescribed controls.
3. Sole prospective test here, duration 8, ideal design. For each setting use $2^{20}$ independent readings in $[0,1]$, randomize order, allow .001 absolute bias per mean plus a one-sided Hoeffding allowance with tail .00025 each. Use zero as high, opposite as low. Reject at most .75 split frequency only if the conservative lower bound exceeds .75. Check power with 20,000 synthetic Bernoulli experiments at the predicted readings with adverse bias, compare the extremal null with favorable bias and check a smaller sample. Seed 74012. All other variants diagnostic. A null constrains this calibrated transfer test only.

## Search log

~~~text
"multiple quantum coherences" zero angle normalization echo loss noise survival fidelity phase scan population certification
site:arxiv.org Loschmidt echo normalization contrast nonunitary dynamics decoherence multiple quantum coherences correct echo zero angle purity estimate
site:arxiv.org "multiple quantum" "purity" normalized intensity phase zero noise decoherence Gärttner echo Frobenius lossy measurements
interferometer absorption losses normalization reference zero phase visibility multipath intensity bounds arm probabilities interferometer imperfect time reversal adjoint passive attenuation
site:arxiv.org no jump probability loschmidt echo backward effective non-Hermitian Hamiltonian adjoint passive loss survival return norm echo
site:arxiv.org "lossy" multiport reciprocity adjoint interferometer optical time reversal transmission matrix absorption phase conjugation matched filter
site:arxiv.org tight bound probability two moments Jensen partial moment semivariance lower bound probability distributions one-sided quadratic constraints
"probability" "sharp" conditional bounds mean squared one sided moments Jensen probability positive excess partial upper moment mean convex dual Bertsimas Popescu
"multiple quantum" phase dependent overlap "decoherence" "purity" normalization nonunitary backward adjoint time reversal Loschmidt echo noise ion Gärttner 2026
site:arxiv.org fidelity OTOCs dissipative open quantum coherence backward dynamics adjoint purity Gärttner multiple quantum nonunitary Lindblad phase rotation readout
site:arxiv.org "adjoint" "multiple quantum coherences" decoherence adjoint map OTOCs phase encoded reverse evolution dissipative purity exact
site:arxiv.org optical interferometry loss dark port intensity zero phase survival normalized lossy unbalanced visibility energy ratio multipath feedback
"tight" "moment inequalities" probabilities given moments sharp bounds Markov Jensen perspective convex mixture Bertsimas Popescu theorem
site:arxiv.org non-Hermitian currents continuity equation imaginary potential total absorbed probability current norm loss optical waveguide
"non-Hermitian" "continuity equation" coupled mode theory waveguide optical local loss current decomposition imaginary onsite potential source term
site:arxiv.org Landau Pollak inequality common projector overlap trigonometric inequality arcsine two states quantum probability lower bound measurement fidelity sharp generalized POVM
site:arxiv.org "overlap" "probabilities" "Landau–Pollak" qubit minimum overlap states one measurement certainty sharp bound
site:arxiv.org quantum fidelity bound pure states overlap classical fidelity measurement outcome distributions Bhattacharyya Fuchs Caves equations triangle transition probability angle
site:arxiv.org weak values pre post selection interferometer projectors lower bound intermediate path probabilities survival probability fidelity postselection two settings
"Loschmidt" "echo" imperfect reversal fidelity quantum Fisher information purity lower bounds overlap contaminated echoes robustness 2025 2026
site:arxiv.org pure quantum states overlap two binary probabilities uncharacterized measurement angle source-device independent triangle inequality self-testing confidences bounded overlap
site:arxiv.org Fuchs Caves 1995 fidelity distinguishability quantum measurement statistical overlap minimum classical Bhattacharyya coefficient arxiv quant-ph/9604001
site:arxiv.org pure state fidelity Bhattacharyya coefficient classical distributions upper bound fidelity POVM Fuchs Caves optimal measurement theorem 2026
site:arxiv.org "Caves" "Fuchs" measurement overlap quantum statistical distinguishability classical discrimination measurements fidelity theorem
site:arxiv.org "behaviors" two quantum preparations one binary measurement overlap energy constraint Van Himbeeck semi device independent prepare measure characterization fidelity bound
"Semi-device-independent" "Van Himbeeck" binary energy assumptions overlap arbitrary measurement two inputs PRX 2017 possible correlations convex combination probability
"semi-device-independent" "energy constraints" Van Himbeeck overlap input states 2017 "Correlations" binary propositions measurement inequality prepare-and-measure edge
"Van Himbeeck" "overlap" binary measurement states "behaviours" probabilities average energy bound shared randomness extreme conditional
"minimal weight" "convex mixture" contamination effect two distributions binary fidelity Hellinger robust lower bound fraction quantum overlap prepare measure
~~~
