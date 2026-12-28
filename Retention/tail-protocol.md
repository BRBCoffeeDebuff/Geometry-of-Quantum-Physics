# 31V · Can timing measurements certify the wave that survives?

28 December 2026 UTC · [Source f5b85c6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f5b85c609946ef24059d25738ecabca95fb6576d) · [31U](silent.md)

## Prior result and scope

An early instrument reports or remains silent. For an initially single excitation, keep the later time modes as a quantum system. Ask how well silence followed by direct timing and one coherent test certifies the remaining state, including inputs entangled with another system. Work in ordinary quantum mechanics to test the interpretation of the fresh-start premise. No new probability postulate is under test.

* [Reich, Gualdi and Koch, Phys. Rev. A 88, 042309](https://doi.org/10.1103/PhysRevA.88.042309), [§II and discussion of totally rotated projectors](https://arxiv.org/pdf/1305.3222). The computational basis plus one equal superposition is an established method of identifying a target process. [Process fidelity bounds, Phys. Rev. A 89, 012323](https://doi.org/10.1103/PhysRevA.89.012323), [Eqs. (44)–(45)](https://arxiv.org/pdf/1401.5964), use these measurements for process fidelity. [Mayer and Knill, Phys. Rev. A 98, 052326](https://doi.org/10.1103/PhysRevA.98.052326), [Theorem 1, discussion before §VI, Theorem 2](https://arxiv.org/pdf/1805.04491), spanning and connectivity and approximate guarantees. Do not claim this is a minimum total number of probes. [Recent preprint on probe geometry, Theorem 1](https://arxiv.org/pdf/2611.40682) investigates control of Haar-average infidelity. Our target is the minimum return for a possibly entangled input, with already known individual slot responses.
* **Exact precedent for unitary errors.** [Haah et al., Proposition 1.9, proof Eqs. (94)–(96)](https://arxiv.org/pdf/2302.14066#page=36) bound the modulus of the eigenvalue centroid by $(d-2+2\cos(\sigma'/2))/d$. Here $\sigma'$ is the shortest covering arc capped at $\pi$. The two opposed phase offsets are their equality example. [Later work on gate fidelity and its deviation, Lemma 4](https://arxiv.org/pdf/2603.07495) also uses convex-hull geometry for unitary errors. We will test extension to environment vectors, with no assumption of a mixture of scalar phase errors, then remove perfect timing. A claim about such a bound for a general channel using the same centroid needs a separate argument.
* [30L](../Absorption/lamps-proof.md) treats the vacuum and one-excitation effects, including the off-diagonal that needs a phase reference. [29M](../LoopPhase/arrival-proof.md) and [29N](../LoopPhase/overlap.md) treat individual coherence checks and possible accumulated phase errors. [26N](../Fields/choice-proof.md) tests an earlier classical label by reversal. Compare these with an **unconditional joint result** for no early report and a specified late projection. An unobserved detector state could record the remaining time label.
* Searches covered null measurements, steering, phase references, certification with one extra coherent input, Schur channels, convex geometry, estimation and subsequent work. Some texts were accessible only by indexed passages. Mathematical locations refer to the linked preprints. No priority assertion for the proposed generalization.

## Test declared before derivation and simulation

1. Start with a local early measurement on a source with an early mode of weight $p$ and arbitrary normalized late state in $d$ slots. Compare an inaccessible tail to an apparatus able to couple to it. Test a phase reversal, independent dephasing and an unread time label. Keep vacuum, loss and no-report probabilities explicit. Show exactly what is unidentifiable even with perfect direct timing.
2. For the latter apparatus fix every individual late mode perfectly in a test with no early wave. Measure the probability G of returning to the equal coherent late input. Seek the sharp worst-case return for all inputs and references. Try to break it with complex environmental tags, pure phases, hidden subspaces, perfect and singular cases. Check dimensions 2, 3, 8, 32, hold out 5 and 17. Use independent numerical minimization, direct joint states and deliberate bad controls. Identity tolerance $10^{-9}$, optimization $10^{-6}$, seeds 3122000–2. Distinguish plotted dimension dependence, optimization, quadrature and counting.
3. Remove perfect slot calibration. Seek a conservative finite bound from the **mean unconditional correct slot rate**, G and upper limit on spurious successful late output for an early-only launch. Apply to $p=.5$, $d=8$, mean slot error at most $10^{-5}$, $G\ge .99$, spurious output at most $10^{-5}$. No fitting to the test pair.
4. One prospective check, four cells of 1,048,576 independent launches each. First cell samples individual late slots uniformly. Require at most one failure, and at most one spurious late success without an early report in the early-only cell. Allow $2\times10^{-6}$ adverse systematic probability shift per rare-rate cell. Require at least .996 in the flat coherent cell. Test the equal late superposition of slots one and two with an early amplitude of the same norm as the whole late part. Reject only if all calibrations pass and the joint no-early and matched late return is below .40, **provided the derived bound supports that rule**. Allow .001 systematic and .003 statistical error per common-rate cell. Demand false rejection below .01. Compare with an intentionally switched channel giving .25 at the target and ideal calibrations. Check miss below .05 at nominal ideal rare calibrations and flag the effect of any actual losses. Simulate smaller 65,536 counts for sampling refinement with 99% simultaneous intervals. These sensitivities are conditional and a practical optical instrument may fail to qualify.

## Search ledger

~~~text
n6474  null result measurement no click destruction coherence remaining photon time-bin single photon conditional state after non-detection tapping optical beam splitter detector inefficiency vacuum projection
n6475  photon path multi path interferometry negative result measurement remove one path no click postselection remaining paths relative coherence single photon interference
n6476  photon vacuum off diagonal coherence generation measurement remote state steering photon counting displaced detector superselection vacuum one-photon measurement positive operator inequality
n6477  single photon pulse early late no click conditioning optical phase reconstruction survival quantum measurement pure loss vacuum homodyne steering Fock qubit
n6478  single photon remote state preparation homodyne conditioning efficiency vacuum coherence balanced splitting single rail qubit phase reference optical measurement no click
n6479  heralded fidelity conditional probabilistic quantum filter performance postselect success probability heralded measurement wrong vacuum temporal modes single photon state trace distance bound
n6480  optical steering noisy measurements single photon no click conditional state vacuum number block dephasing inconsistency precision calibration POVM distinguish detector
n6481  single photon absorber null measurement time bins conditional wavefunction early late no signal weak measurement causal detector detection probabilities
n6482  quantum process fidelity bounds classical basis measurement and one superposition state Fiurasek minimal inputs all basis plus one balanced verification gate worst case fidelity Hofmann
n6483  single superposition probe plus computational basis state channel verification d+1 Mayer Knill gate fidelity verification minimum tests extension worst-case fidelity channel graph
n6484  dephasing quantum channel Schur multiplier minimum input output fidelity completely bounded fidelity convex hull diagonal unitary worst case entangled reference bound average computational basis
n6485  quantum channel worst case fidelity dephasing Schur channel entanglement fidelity centroid regular simplex convex hull correlation matrix flat coherent state product probe
n6486  geometric inequalities unit vectors origin convex hull norm of sum maximum n minus 2 sphere hemisphere sum vectors Caratheodory centroid sharp bound unit vectors
n6487  time bin coherence worst case quantum channel fidelity uniform superposition and one basis tests time-bin qudit local phase disturbance quantum memory verification
n6488  two orthogonal pure state process certification arbitrary quantum channel basis plus one equal superposition d+1 Mayer Knill Fiurasek gate fidelity analytical lower bound process tomography
n6489  geometry extremum norm sum unit vectors zero convex hull n-2 hemisphere center sphere centroid d dimensions problem inequality elementary vectors
n6490  arbitrary Schur channel worst-case diamond distance bound dephasing worst case state match entanglement fidelity uniform superposition errors channel average
n6491  maximum modulus sum unit complex numbers not on semicircle n minus 2 convex hull distance points unit sphere centroid in convex hull inequality
n6492  Mayer Knill process fidelity graph basis plus one superposition worst-case state fidelity minimum number quantum memory measurements followup 2026
n6493  dephasing quantum process fidelity computational basis projectors maximally coherent state single probe time bins quantum memory verification
n6494  worst case fidelity vs entanglement fidelity dephasing channel sharp bound unitary channel average gate fidelity trace optimal diamond norm unitary d-2 trace 2 infidelity
n6495  worst-case gate error rate tight lower upper bounds function average fidelity diamond distance Sanders Wallman unitary Ekert Nielsen sharp trace unitary polygon 2026
n6496  quantum worst-case entanglement fidelity minimum gate fidelity general quantum channel Kraus trace norm sharp lower bound average gate fidelity worst input ancilla d
n6497  minimum fidelity dephasing channels Schur product correlation matrix entrywise channel fidelity worst case entanglement fidelity comparison convex hull bound
n6498  unitaries diamond distance trace fidelity sharp bound tight d minus two arccos optimal unitary channel distance Hilbert Schmidt standard operator percentile
n6499  Schur multipliers distance to identity positive correlation matrices diameter trace inequality quantum fidelity worst-case diagonal channel
n6500  site:arxiv.org 2611.40682 Probe geometry cost quantum gate certification
n6501  quantum worst case fidelity bound trace unitary d-2 entanglement fidelity unitary diamond distance eigenvalue convex hull tight trace formula 2025 unitary sharp
n6502  "diamond" "unitary" tight average fidelity error bound unitaries trace d-2 maximum fidelity arxiv sharp distance arc
n6503  dephasing channels diamond norm Schur multiplier diamond distance identity gram matrix maximum state fidelity equicorrelation dephasing channel worst case matrix probability distribution convex hull phase
n6504  centroid unit vectors convex hull distance norm sum maximum zero convex hull not in hemisphere d minus 2 extremal vectors length sphere inequality proof
n6505  Reich Gualdi Koch minimum number gate characterization 1305.3222 rotated state DOI Mayer Knill 1805.04491 process fidelity DOI 1401.5964 quantum process fidelity bounds Fiurasek DOI
n6506  Schur channel dephasing channel worst case fidelity diagonal Kraus entanglement fidelity tight trace minimax average fidelity orthogonal state probability worst quantum gate 2026
n6507  distance to identity for Schur channel Hadamard pure dephasing Kucerovsky Buscemi diagonal Kraus preserve basis theorem channel DOI
n6508  optimal diamond distance average fidelity unitary trace equivalent bound Qiu 2026 tight trace only bound unitary channels average infidelity worst case dimension d
~~~
