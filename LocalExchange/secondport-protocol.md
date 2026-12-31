# 66C · Can a single final port expose coherent geometry in a thermal receiver?

31 December 2026 UTC · [Source 5cc4975c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5cc4975c90c1bd064fb9dfbb66af94a2089fbdb6) · [Plan](../RESEARCH_PLAN.md)

## Prior work and limited question

Run the [66B](sharedblank.md) pair experiment on three cyclically chosen programs. On each launch score only whether the final record belongs to the **second** program. Compare a stochastic receiver with an arbitrary number of hidden states and a coherent one with a degenerate ready subspace. Keep the same common equilibrium, conditional thermal blank, protected unaddressed ports, fresh thermal contacts and reversed first pulse.

* [Budroni et al., Eq. (9), Fig. 2 and Appendix A1](https://arxiv.org/pdf/1302.6223#page=4), [PRL](https://doi.org/10.1103/PhysRevLett.111.020403), give the original Leggett–Garg bound 1 and quantum maximum 3/2 for standard sequential projective measurements. A relabeling and affine transformation gives the relevant three-setting bound. Treat the abstract geometry as established. [Earlier project trine](../OpticalStates/threepoints.md) already uses the same 120° directions.
* [Overlap inequalities, Eqs. (2)–(3)](https://arxiv.org/pdf/1902.11039#page=2) and [Siddiqui, §1](https://doi.org/10.1098/rspa.2026.0596) study overlaps of states. Their pure-state cycle objective has different signs and normalization. [Fine's theorem in Specker's scenario](https://arxiv.org/abs/1410.7760) distinguishes several assumptions behind noncontextuality tests. We target a specified physical model, without a universal classical exclusion.
* [Crooks, Eqs. (10)–(11)](https://arxiv.org/pdf/0706.3749#page=2), [PRA](https://doi.org/10.1103/PhysRevA.77.034101), gives the equilibrium reverse map. [Alhambra et al., Eq. (16)](sharedblank-protocol.md) give the unitary construction. [Lostaglio, Alhambra and Perry, Eq. (4) and §2.2](https://arxiv.org/pdf/1607.00394#page=3), [Quantum](https://doi.org/10.22331/q-2018-02-08-52), give the thermal swap. Treat these as prior work.
* Searches covered temporal inequalities, time reversal, overlap geometry, thermodynamics and degenerate controls. The remaining comparison is an implementation with finite bath, one charged symbol per port, no intermediate observer, a single cyclic score and explicit failure controls. Coverage is incomplete. No priority claim.

## Design before calculation

Use a two-dimensional blank at zero and three orthogonal marks at gap $\epsilon>0$. Give each pulse a fresh thermal ladder with 32 levels and adjacent population ratio .95. A program swaps the selected ready ray at each nonzero bath level with its own charged mark one level below. Use a uniform choice of ordered pairs 12, 23, 31 and trine rays on the Bloch sphere. Score the second port as one, all other outcomes as zero. The first program uses the inverse unitary with a fresh bath. Include spontaneous lowering of a previously raised addressed port as a calibration. Verify energy, bath boundary levels, equilibrium and the hidden stochastic ceiling, including a full dephasing control, unequal phase and a broken protection or reversal. Compare to ordinary coherent modes.

Use independently assembled unitaries and a Kraus or block formula, $10^{-10}$ checks on probabilities. Scan the number of levels separately and vary bath temperature. Retain every attempt and log blank, first, second, invalid, dark and multiple records. With 200,000 independent launches per primary design, seed 66003, reject the stochastic model if the average exceeds $1/3+.011$ and aggregate adverse bias is at most .003. Check whether this precision suffices. Noise and other pair choices are diagnostics only.

## Search log

~~~text
site:arxiv.org coherence witness overlap inequalities three states trine pairwise overlaps 1/4 contextuality basis-independent Galvão Brod quantum advantage
site:arxiv.org trine qubit Leggett Garg 3/2 three event probabilities Wigner inequality temporal pair overlap marginal uniform Specker anticorrelations quantum
site:arxiv.org noncontextuality pairwise exclusivity trine qubit three dichotomic outcomes LSW Specker quantum anticorrelation sharp 3/4
site:arxiv.org energy conserving thermal operations detecting coherence noncommuting energy degenerate states contextuality thermodynamics detailed balance channel witness Leggett Garg
site:arxiv.org temporal inequalities detailed balance unital quantum channels sequential measurements time symmetric projection correlations Lüders maximally mixed state macrorealism
site:arxiv.org sequential thermal operations time reverse detection quantumness reversibility detailed balance transition probabilities witness contextuality coherent Markov chains
site:arxiv.org Leggett Garg cyclical anticorrelation "3/8" maximally mixed quantum projection three sequential measurement quantum bound 9/8
site:arxiv.org triangular inequality "9/8" three sequential projectors probability contextuality quantum marginal cyclic exclusivity trine anti correlation
site:arxiv.org quantum violation classical overlap inequalities 3 states pairwise overlaps partial distinguishability detection 2025 2026 graph inequalities triangle
site:arxiv.org quantum detailed balance channel quantum dynamical coherence witnesses populations equilibrium correlation measurement noninvasive three observables POVM Petz retrodiction contextuality time reversal
site:arxiv.org finite bath thermal operations beta swap exact probability excitation qubit oscillator U energy conserving thermomajorization truncation bound
site:arxiv.org quantum advantage thermo majorization noncommuting degenerate subspace thermal state stochastic detailed balance sequential absorption thermodynamics contextuality reverse pair
~~~
