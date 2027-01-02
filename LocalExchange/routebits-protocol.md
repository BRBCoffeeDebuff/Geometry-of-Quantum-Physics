# 69C · How much information about all the routes can a private meter contain?

31 December 2026 UTC · [Source dbb42dd0](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dbb42dd044b7710eee841de18f0181679e646343) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Keep exactly the $m+4$ pulses, two discarded buffers per end, random neighboring XZX test and outside access of [69B](routeguess.md). Change only the target. Bound the quantum mutual information in bits between the interior Z word and the outside system at a given mean negative rate. Ask for sharpness with uniform route probabilities and pure conditional tags. Distinguish the value before a measurement from the amount a specified reader obtains and from thermodynamic cost.

## Related results

* [Coles, Theorem 1(i), (9) and following replacement](https://arxiv.org/pdf/1110.1664#page=4), [PRA](https://doi.org/10.1103/PhysRevA.85.042103), already gives the conditional entropy as relative entropy to the dephased state, including degenerate projectors. Part (iii) supplies a complementary approach to guessing. [Bagan et al., (18)–(19)](https://arxiv.org/pdf/1509.04592#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.116.160406), give the coherence and measured path information comparison for pure tags. See the [later entropic bounds](https://doi.org/10.1103/PhysRevA.102.022224). These do not by themselves optimize over our six local signs.
* [Wunderlich and Plenio, II A](https://arxiv.org/pdf/0907.1848#page=2), [IJQI](https://doi.org/10.1142/S0219749910006356), reduce purity estimation by stabilizer symmetry. [Efficient estimation of multipartite quantum coherence, (2) and II B](https://arxiv.org/pdf/2010.02612#page=1), [PR Research](https://doi.org/10.1103/PhysRevResearch.3.023228), uses spectral majorization and stabilizers. [Bipartite entanglement of noisy stabilizer states, Theorems 5–6](https://arxiv.org/pdf/2406.02427#page=4), [ISIT](https://doi.org/10.1109/ISIT57864.2024.10619666), uses syndrome entropies for coherent information under noise. Here only part of a train is read and there is no prescribed Pauli channel.
* Searched earlier references and later applications including graph states, subsystem dephasing, partial coherence and parity-constrained statistical mechanics. Indexed results and accessible preprints only. No priority claim.

## Before calculation

Try measuring the commuting signs after dephasing as a mathematical comparison. Check which sign patterns become equivalent and whether ignoring the buffers or assuming independent errors loses tightness. Compare a Gibbs optimization to full probability enumeration and density matrices for short trains. Hold out $m=4,\epsilon=.0015$, odd lengths and long trains. Try arbitrary imperfect mixed states, a readable rare complete copy, a pure conditional marker and a model with no accessible meter. Break the guard restriction. Test algebra at $10^{-9}$, sampling at five standard errors, seed 69003. Use only the same single statistical certificate as 69A. A bound on stored information is insufficient to assert a heat or action cost.

## Search log

~~~text
site:arxiv.org quantum coherence intrinsic randomness equivalence conditional entropy projective dephasing side information measurement relative entropy Coles Yuan
site:arxiv.org "graph states" "stabilizer" "relative entropy of coherence" tight lower bounds stabilizer measurements maximal entropy syndromes graph diagonal states
site:arxiv.org wave particle complementarity entropic distinguishability multi-path information which way Holevo relative entropy coherence Bagan
site:arxiv.org "coherence" "stabilizers" worst case "stabilizer" relative entropy measured expectation quantum many body stabilizer witnesses
site:arxiv.org sharp uncertainty "side information" stabilizer syndrome entropy graph state conditional entropy bounds chain cluster state measurement subset
site:arxiv.org "Holevo information" group covariant ensembles which-way entropic bounds partial local fringe visibility phase damping multiple paths
site:arxiv.org Gibbs maximum entropy joint stabilizer measurements entropy witness graph states commuting stabilizer average energy twirl
site:arxiv.org "syndrome" conditional entropy subsystems Pauli noise graph state entropy stabilizer thermal states Ising partition function parity
site:arxiv.org dephasing "relative entropy" projective measurements quantum side information intrinsic randomness higher rank projectors 2025 2026
site:arxiv.org Coles "relative entropy" "measurement" "Z" quantum discord conditional entropy pure tripartite dephasing projective information coherence 2012
site:arxiv.org "stabilizer measurements" "coherence" lower bound relative entropy coherence graph states experimental measurement cluster Ding
site:arxiv.org "relative entropy of coherence" graph states stabilizer linear constraints entropy optimization fidelity witness bound cluster states stabilizer subgroup
site:arxiv.org "quantum coherence" estimation stabilizer majorization graph state upper lower entropy 2025
site:arxiv.org sharp "Holevo" "path information" 2026 coherence interferometer multiple paths wave particle duality which way relative entropy observational
"Estimating purity and entropy in stabilizer state experiments" DOI journal
"Bipartite entanglement of noisy stabilizer states" doi ISIT
site:arxiv.org even parity binomial conditional maximum entropy ensembles constraints Gibbs parity spin Ising 1D transfer matrix
site:arxiv.org "partial decoherence" "distillable entanglement" Coles quantum information missing information premeasurement relative entropy entropy conditional
site:arxiv.org "conditional entropy" "projective measurement" "relative entropy" Coles 2012 entanglement generation missing information dephasing  2011
"Efficient estimation of multipartite quantum coherence" "stabilizer" multipartite states 2025 lower bound relative entropy coherence follow-up graph
"Unification of different views of decoherence and discord" dephasing projective relative entropy coherence measurements conditional entropy 2026
site:arxiv.org "syndrome entropy" graph states conditional entropy measurement dephasing entropy exchange 2026
site:arxiv.org "cluster state" "path distinguishability" entropy "stabilizer" coherence dephasing relative entropy partial measurements information gain environment parity
~~~
