# What does a third port tell us about the Born rule?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-four-meters-settle.md) · [Reproduce this chapter](#replay)

**We can explain why one family of detector models selects an exit with probability equal to its initial squared wave amplitude.** One simple comparison constrains the allowed noise. We still have to supply random reports, a rule for renormalizing the whole wave, and an amount to be shared. No experiment here demonstrates a departure from quantum mechanics.

## A test you can picture

Split a wave equally three ways. Each meter can double its component or halve it. After a change, restore the total squared length to one. All meters follow the same rule, using only their current share to choose which gain to report.

First operate the second meter alone. Then, on fresh runs, operate the first meter before the second. Keep every run, regardless of what the first one said. Does the second meter stretch its wave just as frequently as before?

| Proposed rule | Second meter alone | After operating the first |
|---|---:|---:|
| Ordinary squared-amplitude update | 40% | 40% |
| A fourth-power alternative | 23.53% | 33.01% |
| Coin unrelated to the wave | 50% | 50% |

These are predictions. The gain labels belong to a weak probe. They are not final clicks. To compare the rules on real equipment we would have to establish the gain factors, check the normalization and test for drift, shared memory and cross talk. [The proposed test](faintport-check.md) uses a change in frequency within one apparatus.

![The fourth-power alternative passes every two-port comparison but changes the second report frequency when a third port can hold part of the wave.](faintport.png)

The surprising point is how much follows if the second meter's frequencies **always** stay unchanged. With just two ports, the first share fixes the second. Many responses can pass that test. The third port holds the balance, so the first share can be made as small as we like while keeping the second share fixed.

The [single-wave proof](faintport-proof.md) uses those tiny changes to restrict the response to powers of the input share. Testing larger changes then leaves only the first power of the share, which is the square of wave amplitude. For doubling and halving, the chance of doubling is 20% on an empty port, 80% on a full one and varies in a straight line between them. Repeated visits drive one reading toward one and the others toward zero. The probability of selecting a given port equals its original share.

The coin in the table passes because it carries no information. The proof requires informative continuous response functions, a fixed finite menu of distinct positive gains, no extra memory and some chance of changing gain on arbitrarily faint inputs. A meter that does nothing until a port is more than 90% full can evade the conclusion. No finite list of settings establishes the entire premise.

## Why a sheet predicts two exits

With two independent occupied directions the state is a plane. Project a unit patch of that plane onto the axes of two exits. The squared area is the chance of that pair in the usual treatment of two occupied fermion orbitals. Why should this probability stay fixed on average while the gains fluctuate?

[Change one coordinate](fairplane.md) at a time. All the projected areas that involve it change by one common factor. The other areas change by another. The squares in the first group add up to the corresponding meter reading. So preserving the single reading on average preserves every pair probability. A change to several coordinates at once can preserve all four meter means while moving one combined pair probability from 33.3% to 80.1%.

The [two-direction proof](quietneighbor.md) gets the needed average preservation from the same untouched-meter condition. Two occupied and two empty directions let us vary how strongly one meter feels the other. [Keeping the gain labels](gainlaw.md) makes a better calibration than testing only the total power. This selects the standard diagonal occupation probe under the model assumptions. Ordinary identical photons can occupy the same output. The model still needs a reason to use a plane with fixed occupancy in the first place.

## Where the time geometry enters

A [surface with the pulse history on its boundary](../ActionScale/boundary.md) gives a minimum equal to a classical wave action. Its depth represents smoothing. This gives a useful geometry for comparing histories. We have no evidence that light moves through an additional time direction.

Could one history already carry the two exits? In a fixed four-output sorter with the geometry of a regular tetrahedron, even the [best continuous wave](sameinstant.md) leaves at least 0.42265 of two units on the dimmest pair. Charging for simultaneous excitation fails. Six [hidden wave shapes](returnmodes.md) can mimic whole pairs if the calibration is incomplete. A signed optical return tests that explanation.

[Six different arrival times](sixdelays.md) can carry those six choices if the sorter has a clock. A stationary device integrating the full wave cannot see the shift. For a clocked device capped at half power per port, the cheapest wave requires six equally weighted frequencies. [Between the marks](betweenticks.md), at each halfway point, the two dimmest meters together take at least 0.615 of two units. A smooth distribution of arrival times cannot supply varying exact pairs in this linear, positive-frequency model.

## End-to-end assessment

| Step | What the geometry buys | What is still supplied |
|---|---|---|
| Propagation and interference | Phase and the least-slope surface compare whole histories | Linear wave dynamics, time reference and boundary data |
| Probabilities | An unchanged second meter fixes a family of gain probabilities | Normalized squared lengths, a prescribed gain operation, random informative reports and a continuum of comparisons |
| A single outcome | Repetition approaches one exit or a set of axes | A rule for stopping, actual transfer, irreversible storage, reset and their costs |
| Universal action | A conserved total can be divided in chosen units | A physical reason the total cannot be continuously rescaled |

For $m$ complex components a single ray has $2m-2$ real coordinates. A complex plane of rank $r$ has $2r(m-r)$. These are the same state sizes as a pure one-particle state and a Slater determinant respectively. With a supplied $k$-gain menu the empty-input probabilities have two independent linear constraints if the gains straddle one, leaving $k-2$ free parameters. The ordinary diagonal quantum instrument uses the same numbers. It predicts the same label sequences in fewer steps. The added value here is identifying which consistency test recovers that instrument, with explicit failures when assumptions change.

The next physical question is what restoring the total actually means. If part of a wave has already passed a meter, can a later gain choice be represented by a real change to that earlier field? A change to what we infer about the past need not change the recorded past. The [next assignment](../RESEARCH_PLAN.md) compares unconditional records before using any later label.

## Replay

From the repository root under the [pinned environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_threeports.py
~~~

The [verifier](verify_threeports.py) runs 58E–58L in a disposable directory and checks 16 tables and eight figures against the tracked bytes. Each linked note includes its literature checkpoint, assumptions, code and checks. These are conditional proofs, calculations and simulated experiments. No detector data have been collected.
