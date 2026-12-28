# 32J · Split one port before any pad receives energy

28 December 2026 UTC · [Source 28aebcd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/28aebcdd5e5ae294c9508ad2b08283d93ca7bde0) · [Earlier unequal backgrounds](rivals.md)

## Originality screen

* [Miyadera and Imai, Generalized Landau–Pollak Uncertainty Relation](https://arxiv.org/pdf/0707.4450), Theorem 2, gives the exact sum bound $1+\|P_1P_2\|$ for a pair of projectors. This is the essential geometric input. [Earlier in this project](../TemporalPaths/weights.md) physically subdividing another beam already tests the invariance of a local probability. [32G](third-protocol.md) credits Rudolph's §III for the largest-overlap qutrit rule. Seek only the implication for a final **energy ordering** with a verified empty input.
* [Cabello, single-qubit POVMs](https://arxiv.org/pdf/quant-ph/0210082), Eqs. (4)–(8), uses a parity contradiction. [Is There Contextuality for a Single Qubit?](https://arxiv.org/pdf/0705.0181), Eqs. (5)–(8), discusses the role of auxiliary degrees of freedom. Here the same apparatus must have a physical subdivision into two outputs and a controlled unused input. The winner may depend on every output. There is no assignment of a value independent of measurement context.
* [Observable nonclassicality witnesses for multiplexed detection systems, 2026 manuscript](https://arxiv.org/pdf/2603.06237), Eqs. (14)–(15), uses correlations in multiplexed detection. Our statistic is one unconditional rate and the mechanism is a single guaranteed transfer to the brightest exit. A general optical threshold or an earlier decision need not obey this model. See [prior light detection review](mixed-protocol.md).
* Searched fine graining, refinement invariance, linear optics and ancillary POVMs, contextuality, preparation uncertainty, higher-dimensional simulations and multiplexed detectors including recent manuscripts. Forward coverage is incomplete and some records were available only as summaries. No priority claimed.

## Comparison and falsification design

Two signal paths A and B admit any normalized coherency matrix independent of the setting. Draw a fresh fair sign. The intermediate port has amplitude $\sqrt p A\pm\sqrt{1-p}B$ with $p=5/8$. Route its orthogonal partner to the lone pad. Physically divide the intermediate port equally into two pads with an unused input. **The largest of all three final pad energies receives the unit**, with arbitrary tie breaking. Compare an incident photon in A, ordinary lossless optics and counting. Test whether the chance of either divided pad winning can exceed one half. Check the equality boundary in p, earlier selection, an auxiliary field with arbitrary coherence and a different splitting ratio. No fit.

* Bound the maximum per-port energy deviation at .008 of the signal norm squared, before auxiliary interference. Allow coherent auxiliary energy at most .0004 of the signal. Determine explicitly whether these joint tolerances suffice. This is a new apparatus condition absent in an arbitrary three-mode test. Keep auxiliary-only trials and failures in the bias allowance.
* One primary comparison. Count a sole hit on either divided pad unconditionally over 4,096 independent launches with random settings. Keep all eight records including no hits. Reject for frequency strictly above .550 if the model implies at most .510 after .010 total bias. Aim for size below .01 and missed rejection below .05 against a calibrated alternative of at least .58. Assume the [32G detector model](third-proof.md) with .96 registration, .000002 independent dark probability per detector per gate, and the same 1% pair and vacuum sensitivities. A single paid unit can go undetected. Unrelated marks and assignment errors count against the bias. No selective subset.
* Verify by direct multiport propagation and by expanding the powers. Seed 3210000 and $10^{-9}$ deterministic tolerance. Use mesh refinement, a saturating distribution and a nonempty auxiliary. Hold out a complex analyzer phase and a mixed input. Include the exact tie and another split. Photon and control trials seed 3210001. Use simultaneous 99% prediction checks and analytic binomial tails. Keep a failed design if a tolerance defeats the argument.

## Search ledger

~~~text
n6752  physical split output classical largest amplitude deterministic hidden variables Born measurement Kochen Specker POVM vacuum ancilla subdivision outcome refinement qubit
n6753  qubit POVM projective measurement splitting one outcome coarse graining hidden variables max overlap argmax ontological models Kochen Specker consistency contextuality
n6754  branch splitting invariance Born rule derivation measurement refinement physical device equal splitting Deutsch Wallace fine graining Zurek ancilla response hidden variable
n6755  Faddeev splitting beam into subbeams detectors intensity hidden variables measurement discontinuity brightest signal Born probabilities classical wave
n6756  one photon threshold classical model photon beam splitter multiplexed number detectors splitting channel classical click statistics HBT contextuality discrimination
n6757  qubit 6 Pauli projectors 4 copies split measurement bound noncontextual hidden matrix largest probability winner take all steering inequalities fine grained uncertainty
n6758  approximate classical simulations of quantum channels qubit Kochen Specker hidden states POVM model generalizing projective measurements winner maximum measurement element
n6759  Rudolph qutrit Ontological Models maximum overlap POVM splitting lower dimensional qubit measurement normalized effects nearest hidden state extension through Naimark
n6760  measurement contextuality qubit POVM antipodal pairs divided effects Busch Gleason effect algebra Kochen Specker classical hidden noncontextual highest energy outcomes
n6761  random access code Bloch sphere three spin components norm constraint finite axes uncertainty relation qubit threshold projectors Pauli Pythagoras
n6762  "Born rule" beam splitter "fine-graining" single photon brightest split detector probability invariant Gleason principle vacuum
n6763  "highest intensity" classical winner take all Born rule photon beam splitter response probability hidden variable fields optical model power max qubit
n6764  multiplexed detectors optical power maximum channel single photon hidden variables splitting distinguish classical fields deterministic nonclassicality witness contextuality arxiv
n6765  qubit POVM projective simulability splitting outputs Kochen Specker ontological model Naimark extensions 2026 context dependence Rudolph qubit
n6766  single photon splitting output Deutsch Wallace branching indifference counterexamples quantum probabilities invariance subdividing branches 2026
n6767  inequalities against maximizing Born probability classical input basis response hidden mode beamsplitters qubits mixed hidden state discrete test
n6768  qubit random access code 3 axes six states 1/sqrt3 Pauli 2001 encoding cube theorem
n6769  Landau Pollak uncertainty inequality mixed states two projections sum 1 + overlap Miyadera Imai theorem 1 arbitrary POVM
n6770  fine grained uncertainty maximal sum probabilities 1 + overlap classical optics single photon projectors Deutsch two settings beam splitting finite inequality classical projective selection strongest port
n6771  single photon interference three detectors one arm split comparison classical deterministic measurement largest output classical fields threshold models quantum probability 2026
~~~
