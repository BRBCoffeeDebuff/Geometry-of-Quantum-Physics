# 27I · What happens if we leave the light on longer?

[Research record](README.md) · [Literature and frozen design](clusters-protocol.md) · [Proof](clusters-proof.md) · [Simulation](clusters.py)

A store that holds two full payments can always cover two marks. So turn down the rate and leave the light on longer. At the same low rate, you get more opportunities to see **four marks very close together**. A two-unit store would have to collect at least two more units during each of those brief intervals.

An ordinary laser pulse is enough for the comparison. Standard quantum optics and the usual semiclassical model both predict random clusters, even in steady light. The semiclassical model prescribes a random count rate from the field intensity. A device that has to pay one full unit out of the arriving wave for every count has an additional constraint.

## What would we measure?

For each pulse, watch the middle 12 milliseconds. Count the one-microsecond windows containing at least four marks. Score the entire launch once if there are twelve or more such windows. Keep all launches, even empty ones.

Under [specific calibration conditions](clusters-proof.md#finite-comparison), the probability of this score is **at least 96.4%** in the ordinary counting model and **at most 50.2%** if the proposed continuous supplier can store two units. The input may fluctuate from trial to trial. Only mean action inside and outside the calibrated frequency band enters the latter bound.

![Simulated qualifying windows per launch and lower probability at a sequence of longer pulse durations](clusters.png)

| Simulation | Average qualifying windows | Launches reaching twelve |
|---|---:|---:|
| Count turns as action arrives | 0 | 0 of 128 |
| Coherent state | 44.30 | 128 of 128 |
| Independent semiclassical Poisson counter with external power | 44.43 | 128 of 128 |
| Exactly 21,600 excitations in one pulse mode | 43.22 | 128 of 128 |
| Coherent state with slow recovery | 0.008 | 0 of 128 |

[Launch records](clusters-gates.csv) · [Summary and sampling errors](clusters-summary.csv). The last line uses a detector that needs 300 ns to recover instead of 10 ns. Seeing no clusters on that detector would say little about the light.

## What if we keep enlarging the store?

For **any one fixed finite capacity**, the [proof](clusters-proof.md#any-fixed-capacity) gives an ideal family of weak, progressively longer pulses and a cluster size that can test it. Even a receiver with arbitrary memory, knowledge of the input and a hidden random seed faces the constraint if every mark is an immediate physical payment. The mathematical limit needs increasingly precise spectral control or a sufficiently small leakage allowance. The required duration can become enormous. It is a different test for each proposed capacity.

The most revealing failure is the powered counter. Its timing agrees with the quantum calculation. It can issue an electronic record without waiting for one unit of optical action to accumulate. A laboratory test would need to establish how much action actually left the proposed store and **when**. No such measurement has been made here.

**Decision.** Counting the turns of a wheel remains a good illustration of one probability law. It fails as an account of repeated local payments across this family of inputs. The result does not distinguish quantum mechanics from semiclassical counting with a coherent input. It leaves open how an absorber can exchange a fixed unit with light and what makes a particular exchange occur.
