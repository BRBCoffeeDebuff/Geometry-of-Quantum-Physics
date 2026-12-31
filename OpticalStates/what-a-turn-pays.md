# Can a shortest turn decide how much light a detector gets?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](what-time-selects.md) · [Replay these fourteen studies](README.md#replay)

**Two receivers can give exactly the same phase answer, take exactly the same shortest turn, and disagree on every payment.** One puts both photons in one exit. The other always separates them. This is a counterexample to using the shortest turn alone to explain a whole deposit.

There is also a positive result. In a particular model of reversible path mixing, the ordinary wave is both the least costly filling of a time boundary and the wave most likely to return to its starting state after random mixing. Those two descriptions give a useful way to check the counting law.

## One example from beginning to end

Start a clock at one of six equally spaced positions. A wave carries its angle. On each launch a switch says which of two triangles drawn on the clock face should label three exits. Choose an exit before learning which pair of opposite times was possible. The exit gives a correct answer if its marked position is closer to the true time than to its opposite. The [six-point rule](sixclock.md) keeps every launch. In the stricter version both photons must reach that same exit.

| Stage | What the geometry fixes | What we still have to supply |
|---|---|---|
| Clock | A reference shared between two arms can carry a readable phase even with fixed total order. | How the reference was made, whether the two arms were prepared jointly and what it cost. |
| Source | A calibrated zero and closure of opposite rotations give integer phase orders. | Why this preparation has order two. A physical conversion between phase order and action. |
| Mixer | With the stated symmetry and spectral condition, one occupied path of order two gives the square of a wave overlap. | A Hilbert-space description and the probability rule for an actual order measurement. |
| Receiver | A passive mixer has a sharp whole-and-correct ceiling of 19/32. Ideal nonlinear controls can reach 90.82%. | A two-photon interaction and the choice of which output pattern should count as payment. |
| Record | The alternative devices can be told apart by monitoring every exit on every run. | A mechanism for an individual event and an irreversible record. |

### How a boundary gives a counting rule

A single wave passes through a 75/25 splitter. Its complex amplitudes can be written as $\sqrt3/2$ and $e^{\mathrm{i}\theta}/2$. Think of the complex overlap of two such wave directions as a dot on a disk. The rim corresponds to changing only the global phase. An order-two preparation winds twice as the dot goes once around the rim.

The rim alone leaves many possible interiors. Require that turning an individual path on any passively prepared wave never gives the first backward frequency. The resulting integrals on circles force an analytic interior. Only the square $z^2$ fits the rim. It gives three amplitudes
$$
\frac14(3,\sqrt6\,e^{\mathrm{i}\theta},e^{2\mathrm{i}\theta}).
$$
Squaring their magnitudes gives 9/16, 6/16 and 1/16 for both, one and neither in the first path. Conventional quantum optics starts from the symmetric two-photon state and gets those numbers by expanding a square. The longer boundary argument shows when that square follows from constraints on the wave. Both approaches assume that a spectral probability predicts a reading.

This disk of overlaps serves a different purpose from the disk filled in the [time-history calculation](onepole.md). In the second picture the boundary is a wave traced out over one cycle. The least average energy of the smooth filling picks out the same ordinary orbit under the assumptions in [52L](orbitreturn.md). Neither disk has supplied a gravitational field or an extra physical direction for light. The shared time origin can be arbitrary.

### Why the shortest turn fails at the next step

![Equal angle costs and opposite physical exits](pairturn.png)

The receiver must turn three independent waves into three recognizable records. Allow free passive mixers. Charge other interactions by the integrated half-width of their spectrum in angular units. The largest angle to be covered is $54.74^\circ$ whether the label means “both photons here” or “one photon at each of the other two places.” Both ideal devices give exactly the same label probabilities for every superposition. Their physical energy patterns have no overlap. The metric prices the control of an optical state. It does not supply the energy label of a detector.

We also looked for an implementation. A single set of arbitrary phases on occupation patterns cannot reach the ideal whole delivery between passive mixers. Three sets suffice, with the [explicit settings](pairplates-data.csv). Two got within about 1.44 failures per million Fourier probes. Exact two-stage synthesis remains unresolved. The nonlinear phase used in the construction already depends on whether two photons occupy the same mode.

## A useful way to try to disprove the wave model

A weak backward frequency alone is unreliable. Hidden higher orders can spread the signal across so many settings that this one line looks small everywhere. It is better to check a return.

![The sensitivity to the splitter and to the meaning of an empty path](singleturn.png)

Choose one of these **alternative** prospective comparisons after establishing which detector can actually be calibrated. The numerical thresholds include the specific allowances in each linked protocol. The common null is at least 10% weight outside the ordinary two-path sector at input order two.

| Test | Required measurement | Rejection rule |
|---|---|---|
| [Random transmission](orbitreturn-check.md) | Projection onto the entire initial pure state | At least 738 returns in 2,500 launches |
| [Fixed 75/25 splitter](singleturn-check.md) | True zero in the other arm, or a complete pure-state return | At least 10,869 returns in 20,000 launches |
| [Controlled 75/25 turn](returnarm-check.md) | One bright bit in an independent, calibrated interference control | At least 21,664 bright results in 25,000 launches |

The shortest sample plan needs the strongest verification of the state. A balanced splitter can miss a sign. An uncalibrated detector can mistake a backward order for empty. An inactive control can give a false perfect return. None of these tests has been run in a laboratory. None distinguishes this construction from ordinary quantum evolution. A claim about multiple tests together needs a new joint error budget.

## Evidence and reproduction

Each reader links to its proof, literature search, frozen comparison, code, data and checks. The [cumulative record](README.md) identifies the local source commits. This series begins at commit 4c6836980c4022a40c82d03a8d66ddb077bd8963. Work after the last synchronized commit is available in the local research branch.

| Question | Evidence |
|---|---|
| Who supplies the clock? | [52A independent reference](clockfuel.md) · [52B joint preparation](insideclock.md) · [52C amount inferred from accuracy](weighclock.md) |
| What actually arrives? | [52D opposite records](pairmixer.md) · [52E passive ceiling](pairpay.md) · [52F shortest interactions](pairturn.md) |
| How could one build it? | [52G one phase layer fails](phasewall.md) · [52H exact construction](pairplates.md) |
| Why integer orders and a square? | [52I empty arm](emptyarm.md) · [52J boundary proof](onearm.md) · [52K instability](weakline.md) |
| Does the counting law survive tests? | [52L random return](orbitreturn.md) · [52M one splitter](singleturn.md) · [52N interference bit](returnarm.md) |

Run from the repository root in the [pinned environment](README.md#replay).

~~~sh
python3 -B OpticalStates/verify_pairclock.py
~~~

The isolated replay reproduced 54 tables and 14 figures byte for byte. The search diagnostics that changed with solver roundoff are [documented here](pairplates-check.md). The evidence consists of conditional proofs, counterexamples, numerical checks and proposed experiments.

**Next question.** We assumed order two to test the rest of the optical orbit. Can a few calibrated turns distinguish that initial order from an unknown mixture without installing a detector that assumes the desired answer? Even success at that task would still require explaining the physical action scale and why a particular record occurs.
