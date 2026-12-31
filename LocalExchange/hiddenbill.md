# 69K · Two conserved readings behind the same optical circuits

[Index](README.md) · [Prior work and test design](hiddenbill-protocol.md) · [Program](hiddenbill.py) · [Data](hiddenbill-data.csv) · [Fringe](hiddenbill-fringe.csv) · [Checks](hiddenbill-checks.csv) · [Trials](hiddenbill-trials.csv) · [Replay](README.md#replay)

**Even a perfect catalogue of a whole class of optical operations need not say which conserved quantity is the energy.** Give the same one-frequency label two possible readings, 1 and 3, with equal probability. Give a double-frequency label the readings 2, 4 and 6 in proportions 1:2:1. The means agree with fixed readings 2 and 4. So does every interference experiment in the class below, including repeated coherent conversions and exchanges. The extra readings can come from a genuine observable conserved during each operation.

There is a price to this counterexample. It needs hidden states, special control of those states and a separation between a conserved quantity and the generator of physical time. In standard quantum mechanics the extra quantity would be a **charge**. Calling it energy requires a separate physical argument.

![Conversion fringes coincide for the two consistent assignments. Reading the extra quantity directly separates them. A deliberately broken assignment fails from one direction](hiddenbill.png)

## What exactly is compared

Use a finite collection of systems with angular generators K. In each subsystem choose labels that diagonalize K. Include a degeneracy label as needed. Preparations may be arbitrary on this logical space. Allow every gate that preserves the sum of K on the sites it uses. This includes arbitrary mixing within a fixed total, controlled versions using a degenerate switch, time evolution and permutations of equal systems. Read labels, including pointer labels after such gates. Local gates may be composed and their outputs used adaptively.

One model keeps exactly these labels with an extra value proportional to K. The other adds a local space at each label. It reproduces the prescribed states and operations after an isometric encoding V. It must conserve a second observable Q as well as the angular generator. This second observable is allowed to have a nontrivial distribution at a single clock label. No meter of Q is included until the direct test below. The comparison does not hold for arbitrary microscopic operations on the enlarged system.

## Which extra quantities can survive every gate?

Here is the finite-dimensional criterion, a special case of [algebra reconstruction](hiddenbill-protocol.md). Require $\widetilde K V=VK$ and $[Q,\widetilde K]=0$ separately. Let $P_k$ and $\Pi_e$ denote the spectral projections of K and Q respectively. Every logical unitary commuting with K has an implementation W commuting with both physical observables and satisfying $WV=VU$ exactly if and only if
$$
 V^\dagger\Pi_e V=\sum_k p(e|k)P_k
$$
for each e, with nonnegative normalized probabilities. The extra observation can know the total clock sector, but nothing else inside it.

**Necessity.** Conjugate the compressed projector by U. Replacing $VU$ by $WV$ leaves it unchanged. Invariance under independent block phases removes cross terms. Invariance under every unitary inside a block makes it scalar there.

**Sufficiency.** Where $p(e|k)>0$, the maps
$$
 V_{ek}=\Pi_e V P_k/\sqrt{p(e|k)}
$$
are isometries on their respective clock blocks, with orthogonal ranges for distinct pairs. Act on each range by $V_{ek}U_kV_{ek}^\dagger$ and by identity outside their sum. This W preserves both charges and implements the gate. The construction respects multiplication on a fixed system. It is the same mathematical observation as recovery of a matrix algebra when a sector label is exposed. [Harlow's reconstruction theorem](hiddenbill-protocol.md) helps explain the distinction between information visible to a family of operations and extra structure in a representation. No gravitational area rule is used.

## A local construction for all commensurate frequencies

Measure frequency in units of $\omega_0$, so $K=\omega_0 k$ for nonnegative integer k on each label. Choose any single-step nonnegative finite-support charge law p and set the conditional law at k equal to the k-fold convolution, with a point mass at zero for vacuum. Encode each label into itself times a vector of square roots of these probabilities on orthogonal charge levels. Distinct original labels stay orthogonal at every level. On several sites use the tensor product encoding and add the charges.

In any group of sites the law of the sum depends only on $\sum k_i$, since the generating functions multiply. The criterion therefore holds **on every local group**. A gate acting on three sites runs on those three physical sites alone. Gates on overlapping groups preserve the encoded states at every step, so induction covers any finite circuit, even with spectators entangled with the active sites. Reading an original label and retaining the rest also preserves the encoding, by construction. Physical swaps of identical sites act correctly. A local implementation and an implementation defined for the larger system need agree only on the encoded states. They can differ substantially elsewhere, as the [check](hiddenbill-checks.csv) shows.

Conversely, if a product encoding permits every conversion between each label k and k distinct unit inputs of the same total, a swap of the two alternatives forces their charge distributions to coincide. Thus the convolution is necessary in this setting. Effects of unknown controls on unprepared hidden states, or an unverified claim of every possible conversion, are outside this result.

For equally likely 1 and 3 the mean at k is $2k$ and the variance is k. The pure local state has that spread. In particular an independent second preparation passes a full local swap test. The [octave sign](octavesign.md) can be perfect. The missing assumption in [69J](octaveswap.md) is visible directly. Doubling one low reading yields 2 or 6. A true high reading can also yield 4. At positive inverse-energy t the two exponential averages differ by the variance of the low exponential score. The earlier statistical example in [26M](../Fields/energy.md) thus has a fully coherent realization on this family of circuits.

## Tests, including a failed control

The calculation uses four binary modes with labels 2, 1, 1, 1, plus a bypass switch. It propagates complex inputs through overlapping gates, checks both commutators, compares full amplitudes with an independent logical calculation, and holds out depths to 100. Both implementations agree to $10^{-9}$ at every step. The changing charges need special hidden control. An apparatus known to act trivially on such states is a different hypothesis.

As a control remove the middle charge level from the high preparation, giving 2 or 6 only. At each matched total mix the two normalized alternatives equally, apply a phase to the low pair and undo the mixing. **Starting with the high note still gives a perfect fringe** $\cos^2(t/2)$ for phase t. The initial test missed the defect. The high input never populates the unmatched level. Starting with the pair instead gives $(1+\cos^2(t/2))/2$ since half its weight is unmatched. Both directions are in the [scan](hiddenbill-fringe.csv). This reverse diagnostic was added after seeing the failed control. It is not a second registered statistical test.

For the proposed independent test read Q directly at k=2 on 96 independent preparations. The fixed assignment reports 4 every time, and the fluctuating assignment half the time. Favor the fixed assignment for at least 72 middle reports. With calibrated absolute bias at most .02 per law, including resolution and missed trials, both directional binomial errors are below .000004. Resolve the three bins with separate standards. This tests two implementations of a new coupling. No number of the stipulated optical measurements alone can substitute for it. Seed 69011, 40,000 simulated batches, five standard errors.

**Decision.** Reject the inference from phase-preserving control alone to a sharp energy. Ordinary quantum theory is simpler than this enlarged model. To identify physical energy one must connect the additive reading to time, work, a scale comparison or another independently justified constraint. A single angular unit, a finite hidden alphabet for each prepared system, and optical unitaries do not supply that connection.
