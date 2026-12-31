# 30B · How many arrivals can one clock read?

[Study index](README.md) · [Prior work and frozen test](sequence-protocol.md) · [Derivation](sequence-proof.md)

Imagine a clock that can hold only zero or one spare unit of energy. Each pulse has two colors, of energy 5 and 6. The receiver reads their relative sign and raises one of two detectors by a prescribed amount. Pay 5, and the higher color leaves one extra unit in the clock. Pay 6, and the lower color needs one unit back. Once the clock is full it cannot accept another unit. Once it is empty it cannot supply one.

**Paying the same total in a different order changes how many complete records can be right.** Send four independent signs. Allow mistakes, but count only four correct labels with all four required deposits and no outgoing signal. Optimize the initial clock separately for each arrangement.

| Deposit sequence | Must settle each time | May settle at the end |
|---|---:|---:|
| 5, 5, 5, 5 | 7.01% | 7.01% |
| 5, 5, 6, 6 | 13.27% | 39.06% |
| 5, 6, 5, 6 | 18.35% | 39.06% |

![Correct whole records with immediate or deferred payments and with no wrong reports allowed](sequence.png)

With one spare unit, a high color followed by a low color can cover a pair of payments. If the receiver must settle now, a contribution that would overfill the clock halfway through is lost before it can help. A collective reader can hold all the pulses and use that contribution. This is an interference calculation. The histories are terms in a sum of amplitudes. Nothing here says a photon chose one history or minimized its travel time.

**If wrong answers are forbidden**, the story changes. A clock with four equally spaced levels can answer one pulse on 75% of runs, two independent pulses on 50%, three on 25%, and four on none. Each successful step requires both colors to have been possible at the same total energy. That removes one clock level from the usable range. A collective reader has the same ceiling for perfect answers. The fall is linear until the budget runs out. An unlimited sequence of fresh clocks would give a different experiment.

There is a revealing failure case. Replace two random signs by two copies of one sign. Even the two-level clock can now give a perfect complete answer on half the runs if settlement is deferred. It has only two candidate messages to separate. The guarantee for every independent string no longer applies.

## Proposed measurement

Prepare a fresh two-level coherent reference per **block**, four independent randomized half-beat shifts, gap $\Delta$, low energy $5\Delta$, and meter gains $(5,5,6,6)\Delta$. Shield the key until the records are fixed. Verify at each deadline that the correct exclusive meter holds the prescribed energy and the associated incident mode is empty. Keep all blanks, partial records, wrong labels, multiple activations and late reports as failures. The ordinary quantum prediction for a closed immediate device is at most .13269751. The specified coherent collective design with equal reference amplitudes gives .390625 when judged at the end. To compare the same final readout, use the final joint score in both arms and certify finality and deadlines independently in the immediate arm. Deferred settlement deliberately violates those deadlines.

Hidden buffering and clock replenishment are the main confounds. Calibrate signal number, timing overlap, both color phases, absence of an extra reference, meter spectra, retention and vacuum checks independently. Use known energy inputs and blank, double and delayed pulses to bound leakage, recovery and misclassification. A verified .003 adverse probability budget gives a single one-sided rule. **13 or more correct complete blocks out of 47** challenges the immediate model, size .00821, power .9592 against the deferred design. See [binomial tails and simulations](sequence-cost.csv). Withdraw if the budget or deadlines cannot be certified. There are 47 independent trials, not 188. No comparison across plotted variants enters this test.

A driven quantum decoder can perfectly separate the orthogonal strings. A classical linear network can reproduce the field transformation and needs extra physics for one exclusive discrete report. The closed comparison distinguishes allowed energy storage and timing of commitments within quantum mechanics. It supplies neither a rule for the occurrence of a single event nor a common energy step.
