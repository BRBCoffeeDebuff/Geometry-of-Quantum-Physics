# 67F · Can two full marks be paid while the other output of a recombiner stays dark?

31 December 2026 UTC · [Source 7457681b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/7457681b2bdcee592a282dfb04b78751864df769) · [Plan](../RESEARCH_PLAN.md)

## Claim to test

One pair of paths, two successive pulses per direct block, one fixed energy unit per pulse, capacity $K$ per direct receiver, no imports. The alternative carries complex local waves of possibly unequal norm, arbitrary multimode shapes and memory. Pay a unit by the gate boundary for each real mark. Use fresh routing choices **after** the two incoming fields are fixed at each gate. Test either the split paths or their calibrated balanced sum and difference. Ask whether the absolute mean dark signal at the recombiner and the probability of a repeat at either direct lamp obey a sharp inequality. Allow arbitrary correlation between the two incoming splits and the marks, even advance knowledge of all direct outcomes. Allow feedback from the first direct gate. No need for one signal to be both measured and recombined.

* [Bolduc et al., preprint Eqs. (2)–(3)](https://arxiv.org/pdf/1402.6487#page=2), [PNAS](https://doi.org/10.1073/pnas.1400106111), relate the ensemble averages and variances of visibility and predictability. [Jacques et al., Eq. (1) and Fig. 1](https://arxiv.org/pdf/0801.0979#page=1), [PRL](https://doi.org/10.1103/PhysRevLett.100.220402), implement a late choice of output reflectivity. Count the per-wave visibility bound, ensemble averaging and the optical choice mechanism as prior. [Grangier, Roger and Aspect's 1986 anticorrelation comparison](../PhaseRouting/FollowUp/experiments.md) already tests single-photon splitting and interference. It does not charge repeated direct marks to a local budget.
* [Chaves, Lemos and Pienaar, preprint Eq. (3)](https://arxiv.org/pdf/1710.07323#page=3), [PRL](https://doi.org/10.1103/PhysRevLett.120.190401), and [Yu et al.](https://doi.org/10.1103/PhysRevA.100.012115) investigate dimension restrictions in delayed choice. [Event-by-event simulation, pp. 7–8 and Appendix](https://arxiv.org/pdf/1408.5593#page=7), [Comput. Phys. Commun.](https://doi.org/10.1016/j.cpc.2014.08.001), includes processor memory. We restrict energy and the calibrated wave transfer while granting unlimited computational memory. [67E](tiltbudget.md) only priced deviations in the incident halves. Search included newer experiments, sampling and local conservation. No priority inference from the accessible corpus.

## Compared records and controls

Use three equally likely schedules. Recombine the first pulse and end the block, read the first directly then recombine the second, or read both directly. Reveal each decision only once the fields have arrived at the choice plane. Count no-report and two-report events, the second schedule even after a blank, and both recombiner ports. The target repeat means a **sole** mark at the same lamp in both direct gates. Compare with an independent photon, a fixed equal wave with limited reserves, an optimized variable split allowed to know the attempted record, and the broken controls of exposing the choice, powering marks externally, and allowing total energy to vary at fixed mean.

Set $K=.5$. Use direct reception efficiency .90 and .0001 false probability per flag, number probabilities .01, .98 and .01 for vacuum, one and two, equal direct splitting. The comparison uses a calibrated interference contrast .988, with independent per-photon loss of coherence, and the same response model on the recombiner. Model the reported dark flag under the alternative by a separately validated **lower** mean response of .9 times the dark fraction for every unit wave up to one, conditional on prior information. This is extra experimental input. The quantum prediction uses ordinary photon loss and thresholding. Check $K=0,1,2$ and held-out $.25,.75$, zero contrast, and held-out contrast .95. Compare the sharp cost from convexity with direct complex mixer propagation, constrained numerical minimization and a refined grid, tolerance $10^{-8}$ in the independent numerical minimum. Validate all pattern probabilities by direct enumeration to $10^{-10}$.

Score in units of the sum across the three schedules. Award the derived minimum total dark flag cost per repeat, subtract every dark flag and multiply by three in a randomized block. Primary comparison uses 300,000 independent blocks, seed 67006, upper rejection threshold .018 with absolute score bias at most .004. Report analytical risk, independent simulations and limits on any physical interpretation. If a control breaks the inference, retain the failure.

## Search log

~~~text
site:arxiv.org interference fringe visibility predictability fluctuating intensity path imbalance pure states complementarity Englert Jakob Bergou postselection Bolduc unequal paths
site:arxiv.org energy conservation single photon indivisibility interference classical models trial to trial energy fluctuation delayed choice anticorrelation detector Grangier local wave hidden variable energy
site:arxiv.org classical wave detector threshold energy conservation single photons visibility "delayed choice" loophole photodetection simultaneous
photon wave particle interference intensity imbalance detector memory gate energy consumption pulse energy conservation complementary single photon delayed choice tests
site:arxiv.org visibility path predictability environment postselection variance joint distribution complementarity fair sampling
site:arxiv.org fluctuations incoming energy visibility anticorrelation inequality Grangier experimental delayed choice single photon wave particle classical complementarity 2025 2026
site:arxiv.org delayed choice interferometer causal hidden variables detector memory cost two consecutive photons interference model prepare measure counterfactual energy finite capacity
site:arxiv.org event-based model simulation delayed choice memory learning wave particle duality quantitative test photon correlations Leggett Garg which way tests 2026
"delayed choice" "photons" anticorrelation interference local energy threshold detector "wave" loophole single photons interference energy conservation consecutive events detector
site:arxiv.org "wave-particle" "fair sampling" inequality variance Bolduc visibility experimental 2025 2026
site:arxiv.org "delayed-choice" "photons" sequential random choice hidden variable model dimension witness 2026 interferometer
~~~
