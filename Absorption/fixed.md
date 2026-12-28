# 30C · Is there a preferred amount for every pulse?

[Study index](README.md) · [Literature and test plan](fixed-protocol.md) · [Proof](fixed-proof.md)

Give the receiver one job. Read a long string of independent arrival signs. Each time, absorb the pulse into one of two meters and pay exactly the same amount. Keep one small clock throughout. A mistake or a missing payment anywhere spoils the entire string.

**A midpoint can emerge from the job we gave the receiver.** Take colors with energies 5 and 6. If the clock can store one unit and we may choose its levels, the best long-run amount is 5.5. Either color can help. One leaves half a unit, the other uses half a unit. The clock can move back and forth. Always paying 5 only allows it to stay still or fill up.

The score here is exact but easy to misread. If the chance of a complete correct string of k pulses falls like $c^k$, we compare c. The larger c is, the longer good strings survive. **Every** fixed finite device in this comparison eventually fails with probability one. We have not constructed a clock that always works.

![Long-run factors at rational gains and the change of ranking for short runs](fixed.png)

The left points use the best choice of levels in a span of one gap at each plotted offset. There is no interpolation between spectra. On the right the lines connect tested sequence lengths. With a short deadline the endpoint can win. For a single pulse its best score is 65.45%, against 50% at the midpoint. After six pulses those complete-record scores are 0.927% and 1.5625%.

## Where the rule breaks

| Clock span in color gaps | Paid per pulse | Best long-run factor |
|---|---:|---:|
| 1 | 5 or 6 | 0.25 |
| 1 | 5.5 | 0.50 |
| 4/3 | 5.5 | 0.50 |
| 4/3 | 5 + 1/3 | 0.52002 |

Give the clock a little more room and it can support a three-step cycle. The third-unit setting now beats the midpoint. The theorem covers **integer multiples** of the gap and an unlimited choice of finitely many internal levels. A clock made of only integer levels cannot pay 5.5 even once. Energy span, level spacing and preparation all matter.

There is also a trap in the word *return*. A three-level clock can return exactly on every **correct** answer. On one pulse this design answers correctly with probability 1/2, incorrectly with probability 1/4 and gives no answer with probability 1/4. The clock changes on wrong answers. Neither output lamp certifies that it was right. This is consistent with the [impossibility of perfect restoration on every accepted answer](deposit-proof.md). Forbidding all errors instead makes the long-run factor zero for every fixed gain.

## A short instrument test

Prepare independent blocks of three random signs as in [30B](sequence.md). Set the same sharp meter gain near $5.5\Delta$ on each pulse. Keep the offset in $[.47,.53]$ gap above the low color at $5\Delta$. A reference **confined to 1.10 gaps** gives at most 12.5% fully correct immediate records throughout that interval. At nominal gain a four-level half-step reference spanning 1.5 gaps gives 28.04%. Use the normalized sine amplitudes in the proof. Count only correct exclusive payments with all three vacuum checks and deadlines satisfied. Keep failures, coincidences, partial transfers and blanks in the denominator.

Independently check both spectra, color separation, excitation number, coherence, meter gain, vacuum sensitivity and retained records with single colors, blanks, doubled pulses and timing shifts. In particular certify the absence of another supply, energy buffer or hidden reference between pulses. Mean energy is insufficient. The gain interval covers uncertainty in the fixed line. It does not cover a continuum of accepted final energies in a single apparatus.

For a verified .003 allowance on joint score bias, **25 or more complete correct blocks out of 117** rejects the smaller closed model with size at most .00662. Power at the adverse design is .95285. [Exact tails and independent binomial draws](fixed-cost.csv). This one test is conditional on isolation and calibration. Other settings were diagnostic. Treat the three studies here as separate designs. If tested together at family size .01, allocate the size across them and recalculate before collection.

**Decision.** This is a conditional engineering optimum within ordinary quantum mechanics. Driven measurement can read the orthogonal signs perfectly. A linear classical network carries the same amplitude sums but needs a discrete detection model. The desired score, energy spectrum, frequency to energy law and exclusive reports were inputs. Maximizing a score is a new assumption about a device. It gives no physical reason for a universal unit of action.
