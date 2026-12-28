# 30E · When are two clock levels enough?

[Study index](README.md) · [Prior work and predeclared comparison](span-protocol.md) · [Proof](span-proof.md)

Start with a pulse whose energies fill a flat band. Send it either now or one reciprocal bandwidth later, the first delay at which the two wave shapes are orthogonal. An ideal analyzer with an external time reference could separate them perfectly. Give our receiver room to absorb the entire band, but require it to supply its own initial clock. It can decline a difficult reading. Every answer it gives must be right.

**Up to half a bandwidth, the best clock puts equal coherent amplitudes at the two ends of its allowed energy interval.** Filling the interval with more levels cannot improve this score. Once the available span exceeds half the pulse bandwidth, some three-level clocks beat every possible two-level clock.

| Initial energy span as a fraction of the bandwidth | Best two-level clock | A three-level design |
|---|---:|---:|
| 0.25 | 21.97% | Cannot improve |
| 0.50 | 50% | Cannot improve |
| 0.60 | 50% | 54.16% |
| 0.75 | 50% | 56.07% |

These percentages count **all** launches. The missing fraction gives no answer. At span .75 the best two-level design uses less than the available range. Choosing the two most widely separated levels instead gives just 7.32%.

![The exact two-level ceiling and a three-level clock with phase arrows that close](span.png)

## What the picture means

At any one total energy, draw an arrow for each way the clock and the incoming pulse can supply it. The arrow length is the clock population for that level. The direction is the phase difference between the early and late arrivals at the corresponding signal energy. When those arrows close, the two arrival alternatives are perfectly distinguishable at that total. The length left over is the amount that must go unanswered. Sum that length over all totals.

At small spans, spreading the arrows as far apart as possible wins, even after accounting for the edges where only one fits. At .75 the shorter angle between the two endpoint arrows has shrunk to a quarter turn. Add an arrow halfway between them and choose the three populations near .293, .414, .293. They close wherever all three fit. The edges still matter. A [129-level numerical design](span-cone.tsv) reaches 58.22% at the same span. The illustrated triangle establishes a failure of two levels, not a proof of the best possible wider clock.

## Testing the clock without assuming it never errs

Use a uniform single-excitation energy distribution on $[5,6]$ in bandwidth units, randomized equally between two delays. Retain a sharp energy gain of 5 on one of two meters and require an empty outgoing signal. The final receiver has residual energies throughout the needed interval. Restrict only the **initial** clock. A clock prepared within .25 of a bandwidth is the null model. Use two levels .50 apart with equal coherent amplitudes for the comparison. The two endpoint preparations and the stationary readout must refer to the same source phase. Dephasing the clock leaves no advantage on the time label.

Give +1 for a correct report satisfying both energy requirements, −4 for a wrong report satisfying them and zero otherwise. Log every launch, including multiple, blank, late and invalid reports. That penalty gives a bound even with mistakes. The smaller clock scores at most .29290 in expectation. The specified larger one scores .50. With a separately verified .005 adverse allowance in mean score, **a sum of at least 1,969 over 4,836 independent trials** challenges the quarter-width model. One-sided size is below .00987 and power at least .95 by a distribution-free bound. [Design and simulations](span-cost.csv).

Calibrate the energy support and isolation of the prepared reference, waveform and delay, incoming number statistics, vacuum sensitivity, energy response, recovery and assignment errors independently with energy eigenstates, reference phase scans, individual delays, blanks and extra pulses. Hidden reference access and counting an incorrect report as blank are particularly consequential. A .005 probability of arbitrary misassignment could change the mean by .025. Withdraw the test if the **score** budget cannot be certified. The other settings are exploratory.

This is a conventional quantum prediction for an isolated receiver. A classical interference calculation reproduces the phase arrows and requires a separate detector law for a conclusive event. The geometry identifies a useful reference preparation. It presupposes the incoming band, time evolution, probability law, energy scale and adjustable receiver.
