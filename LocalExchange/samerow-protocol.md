# 78G · Can we reuse the same physical detector for each repeated path without assuming a threshold?

1 January 2027 UTC · [Source 2e71e8d3](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2e71e8d3831c0dcb7eb8f90bff5da58960ac2899) · [Plan](../RESEARCH_PLAN.md)

## Small claim

Replace [78F's unknown monotone response](softlamp.md) and continuous mixer with the established state-specific four-dimensional parity proof, seven complete settings and ten supported rays. Require the entire incoming amplitude row of every scored ray, including its sign, to reach the **same physical receiver** on its two occurrences. Count a success if exactly one recorded flag appears and that flag is on a supported port. Keep every gate, including marks in the complementary outputs. Try to route all ten consistently with four devices and find the minimum number of distinct receiving devices for those rows in a simultaneous, no-time-multiplexing implementation. Contrast with preserving all eighteen rays in the state-independent construction. Find the sharp success probability for context-independent receiver tables allowing arbitrary correlated precommitted randomness. Try to evade it with mismatched routing, silent selection and tiny row errors.

## Prior work

* [Cabello, Estebaranz and García-Alcaine](https://doi.org/10.1016/0375-9601%2896%2900134-X), Phys. Lett. A (1996), [Eqs. 1–9](https://arxiv.org/pdf/quant-ph/9706009#page=2) and especially [10–19](https://arxiv.org/pdf/quant-ph/9706009#page=4). Both sets of rays, the prepared state, the smaller support sets, their linear spans and the contradiction by odd versus even are prior. Read the four entries as path amplitudes of **one** photon. [Cabello](https://doi.org/10.1103/PhysRevLett.101.210401), PRL (2008), [Eqs. 1–2](https://arxiv.org/pdf/0808.2456#page=1), already counts failed product constraints to obtain seven versus nine in the state-independent example. A bound from one failed basis is a direct consequence.
* [Svozil](https://doi.org/10.3390/e27040387), Entropy (2025), [§§I–II](https://arxiv.org/pdf/2501.15261#page=1), relates distinct labels within each context to coloring. Matching physical receivers is an application of coloring. [D'Ambrosio et al.](https://doi.org/10.1103/PhysRevX.3.011012), Phys. Rev. X (2013), [discussion around Table II](https://arxiv.org/pdf/1209.1836#page=4) report 55% detector efficiency and fair sampling for a separate optical test. [Ion experiment](https://doi.org/10.1126/sciadv.abk1660), Science Advances, [abstract](https://arxiv.org/abs/2112.13612), addresses detection and compatibility in a different implementation.
* [Kunjwal and Spekkens](https://doi.org/10.1103/PhysRevLett.115.110403), PRL (2015), [Eq. 11](https://arxiv.org/pdf/1506.04150#page=4), derive a $5/6$ operational preparation-measurement correlation bound without assuming outcome determinism. A model supplying a joint table of responses to all rays makes a stronger assumption about marks. It must not be inferred from observed single-port marginals. Search covered the original and follow-up literature on repeated effects, chromatic number, physical labels and detection. Open texts and indexed results only. No novelty claim for contextuality, the inequalities or their interpretation.

## Registered checks

Use the seven subspaces of Eqs. 13–19 completed to the corresponding four-row bases of Eqs. 1–9. Test all inner products exactly before normalization, compare normalized photon probabilities and direct propagation to $10^{-8}$, verify the routing by a distinct check and enumerate all ten-bit assignments. Seek an explicit attaining table. Expose the difference between matching marginal response and a joint preassignment. Test an arbitrary tiny leak into a repeated row with no detector continuity assumption. Diagnose the full nine-basis case separately.

Uniformly choose one basis after commitment. Use one photon in the normalized path state proportional to $(0,1,-1,0)$, uniform end-to-end efficiency .95, .005 adverse probability per trial on each side conditional on history, and .001 separate joint calibration risk. If a bound exists take 2,048 scheduled trials with the smallest upper binomial cutoff at size .001. Require power .95. Compare 100,000 simulated batches or equivalent analytic samples. Use seed 78007. Keep one decision, any variations diagnostic.

## Search log

~~~text
site:arxiv.org quantum contextuality Cabello Estebaranz Garcia Alcaine 18 vectors 9 bases parity proof BKS four dimensions table
site:arxiv.org state independent noncontextuality inequalities 18 rays 9 bases Cabello 7 9 parity proof apparatus observable test KS single photon
site:arxiv.org experimental test contextuality single photon 18 rays 9 contexts efficiency no fair sampling output events parity Cabello four-dimensional state independent
site:arxiv.org KS 18 ray 9 context Kochen Specker 8/9 winning probability exactly one assignment context independent value colouring
site:arxiv.org noncontextuality inequalities Spekkens 18 ray 5/6 response functions operational equivalences measurement outcome deterministic Cabello
site:arxiv.org detector dependent contextuality permutation physical output labels mismatch 18 rays detector swapping assignment response photons no click anticorrelation
site:arxiv.org detector inefficiency loophole measurement context response mislabeled permutation fair sampling contextuality counterfactual identity detection efficiencies Cabello
site:arxiv.org 2025 2026 contextuality loophole single photon Kochen Specker fair sampling loophole experimental inequalities 18 ray measurement
site:arxiv.org detection mismatch randomized assignments detector scrambling permutation attacks detector efficiency threshold measurement bit mapping calibration
site:arxiv.org 18 ray parity proof detection model assigning deterministic response to context of output detectors 18-9 loopholes single-system
Kochen Specker 18 ray "edge coloring" detector labeling five colors Cabello 18 vertices 9 contexts chromatic number implementation
site:arxiv.org 18 vector KS set orthogonality graph five coloring chromatic number vertices contexts edge chromatic 18 rays
Cabello 18 ray 9 basis Kochen Specker optical implementation same detector for each projector routing five detectors identity repeated outcomes guard output
site:arxiv.org implementation Kochen Specker "same detector" operational measurement compatibility identical shared events context independent single photons Cabello
site:arxiv.org contextuality detector identity effects "same physical" 18 ray Kochen-Specker optical multiport same measurement component common path
site:arxiv.org Kochen Specker 18 contextuality parity graph 9 graph rook graph chromatic index Vizing five edge colouring rank one basis hypergraphs
Kochen-Specker detector noncontextuality 18 vectors experiment fixed detector passive optical switching 5 output ports photon contexts parity fair sampling 2026
site:arxiv.org "same projector" "same" context measurements optical setup preserving measurement identity path identical projector noncontextuality loophole
site:arxiv.org 18 rays state independent Kochen Specker chromatic contextuality coloring bases 5 detector colors Svozil
Cabello "10 vectors" seven contexts state specific Kochen Specker 6/7 test contextuality inequality state-specific parity proof experiment
site:arxiv.org "10 rays" "state-specific" Cabello parity proof implementation 7 tetrads detector labeling noncontextuality
site:arxiv.org "10 vectors" Kochen Specker state specific 7 sets 4 colors parity bound optical
state dependent parity proof ten rays seven contexts single photon efficiency Cabello row labels detector implementation four ports projective repeated rays
~~~
