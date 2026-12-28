# 29M · Could the surface tell us when the wave arrived?

[Research record](README.md) · [Proof and checks](arrival-proof.md) · [Originality screen and frozen experiment](arrival-protocol.md) · [Code](arrival.py)

Suppose a wave arrives in one of 32 time slots, all equally likely. We keep the returning light. Another observer gets whatever the recording surface retained, with no clock label from us. How often could that observer name the right slot?

Use a separate batch of probes that span neighboring slots. If a device stores a very clear record of which arrival passed, the two alternatives leave different traces. That makes it harder to recombine them into one bright output. We can put a number on the tradeoff without knowing how the device stores the record.

**At a true mean neighboring error of 1%, no separate observer can get more than 19.96% of the arrivals right in this model.** That ceiling is attainable. The same error also permits a completely uninformative record, with 3.125% correct by guessing. A measured error is evidence about what a record *could* contain. It does not establish that a timestamp exists.

![The best possible guessing rate rises as neighboring interference degrades. The optimal mistakes cluster near the true arrival.](arrival.png)

## A picture that explains the bound

Picture a fuzzy mark on a circular dial. Shifting the arrival by one slot shifts the mark. A narrow mark makes a good clock reading. Two shifted copies then overlap less, so their waves are easier to distinguish and the port intended to be dark brightens. The error is one quarter of the squared distance between the two amplitude patterns. The [proof](arrival-proof.md) shows that shifting a single pattern can attain the best possible result even though the upper bound allows completely asymmetric records.

What shape should the mark have? For a displacement of j slots around a dial of n, the optimal amplitude is proportional to

$$
r^j+r^{n-j},\qquad 0<r<1.
$$

Each term decays with the number of steps traveled around the dial in one direction. Square the normalized amplitude to obtain the distribution of guesses. At 32 slots and 1% error, $r=0.81426$. A mark keeping only the shorter direction gives 19.931% correct after its decay is separately adjusted, against 19.959% with both terms. With four slots at 5% error the difference is larger, 51.54% against 52.88%. Three slots tie because only two distinct distances occur. See the [comparison](arrival-distance.csv).

This is a solution of an optimization problem about the record. The two terms describe a profile on a periodic set of labels. They carry no implication that a photon circles the clock, follows a shortest route through time, or travels backward. The sharp curve follows from ordinary quantum state discrimination and a discrete wave inequality.

## How to make the measurement

Use a reproducible single-excitation source, a periodic set of orthogonal time bins, the same device in every mode, and a calibrated two-port analyzer on the returning signal. Include the last-to-first comparison by a controlled delay. On each test launch draw a neighboring pair uniformly. Send equal amplitudes with the relative phase chosen secretly from 0, 90, 180 and 270 degrees. Recombine at that same phase. Score the matched output zero and the opposite output one. For an outcome outside the pair, including vacuum, count half an error on average. For the binary design make that decision with an independent fair coin. Every launch counts. A readout failure with no reliable mode classification needs its own uncertainty allowance.

To audit an actual recorder, interleave equally likely single-bin inputs without leaking which trial type is coming. Commit the observer's guess before revealing the bin. The bound concerns the ability to guess from the auxiliary record alone, before the analyzer communicates its settings or readout. The interference test itself does not require access to that record.

**Proposed rejection rule.** An observer able to guess at least half the arrivals requires a mean error of at least 6.69873%. Allowing up to .002 absolute bias in either direction, **five or fewer errors in 198 independent probes** rejects that ability at one-sided size below .01. At 1% true error the worst-case power exceeds .966. This is the [prespecified comparison](arrival-cost.csv). Quoting the tighter 19.96% ceiling from a *sample* error of 1% would require propagation of the upper confidence limit. The 198-shot test targets 50% only.

Characterize pulse overlap, unpopulated modes, multiple excitations, timing leakage, phase drift, loss, detector confusion, dark counts, dead time and correlated preparations independently. One implementation could use a programmed finite register with an explicit vacuum outcome. A photon-counting realization needs to bound discrepancies from this projective single-excitation model. Interleave reference runs to check drift, detector recovery and hidden trial-type cues. A violation first challenges those premises. No data from a laboratory are claimed.

## How an apparently perfect test fails

Let the device forward the wave perfectly on 20% of launches. On the other 80%, absorb it and retain its bin. Every surviving pair interferes perfectly. The observer can guess correctly on **80.625%** of single-bin launches. Dropping the missing trials would suggest the chance ceiling of 3.125%. Keeping them gives 40% mean error. Adding a separate survival measurement recovers the sharp 80.625% bound for this example. [Loss table](arrival-loss.csv)

The [earlier circle](overlap.md) showed how small neighboring errors can hide a reversed distant fringe. This note explains why such a reversal need not entail an accurate time record. A deterministic phase change can alter the fringe without storing a label at all. Both findings concern geometry of states accessible at a boundary. We still need a physical rule for an individual detector event, calibrated energies and a reason for a universal unit of action.

[Tables](arrival-data.csv) · [Shifted patterns](arrival-example.csv) · [Alternative optimizer](arrival-position.csv) · [Random devices](arrival-random.csv) · [Failures](arrival-failures.csv) · [Synthetic trials](arrival-trials.csv) · [Plot](arrival_plot.py)
