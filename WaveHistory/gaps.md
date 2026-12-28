# 27H · How much light could arrive between two marks?

[Research record](README.md) · [Prior results and frozen comparison](gaps-protocol.md) · [Proof and counterexamples](gaps-proof.md) · [Experimental design](gaps-test.md)

Imagine a store that holds enough for one and a half payments. Two bills for one unit each arrive close together. Even if it starts completely full, it must collect **at least half a unit between the bills**.

[The last test](wheel.md) assumed that every launch supplies exactly the same smooth stream of action. What if some launches deliver almost nothing and others bring an enormous surge? A rare surge could pay both bills easily. Seeing some close pairs would tell us little.

There is a better question. **How fast would the supply have to run?** If one gap is ten times shorter than another, the required average power is ten times greater. Give the shorter gap ten times as much weight, up to a cap for clock errors. Include every launch, giving zero to the ones without a usable pair.

We can bound that average using the spectrum of the light, even without knowing its individual waveforms. A narrow range of frequencies limits how tightly a wave can concentrate its action in time. A small amount of light outside the range can help. The calculation charges that light separately.

![A capped score for pair spacing, the accumulated contributions and simulated results for the three mechanisms](gaps.png)

## A worked comparison

Take a 100 kHz band. A gap of 100 nanoseconds is 0.01 of the corresponding 10 microsecond time scale. Collecting half a unit in that gap takes a rate of 50 units per time scale. Allowing a nanosecond of error at each end reduces the score to about 49. A gap of one microsecond scores about 5. The shortest gaps can score at most 250.

Under [the calibration assumptions](gaps-test.md), any continuous supplier with a store of at most 1.5 units averages at most **2.466**. The ordinary quantum calculation gives a conservative lower bound of **2.892** for two photons in one specified pulse mode. Neither bound needs a fit to the simulated records.

| Mechanism | Mean score over 300,000 simulated launches |
|---|---:|
| [One wheel counting turns](wheel.md) | 0.629 |
| Two photons in one pulse mode | 3.562 |
| A larger store with programmed timing | 3.561 |

[Counts](gaps-counts.csv) · [Sampling errors](gaps-test.csv). In the quantum simulation, only 3,213 launches had measured gaps under 100 ns. They contributed about one third of the score. The larger store knows the pulse total and starts with a charge selected together with its timing thresholds. It gives the same distribution as ideal quantum counting in this experiment. A detector that draws the needed energy from a battery can escape the small-store limit too.

**The hard part of an experiment** is connecting a recorded time to a genuine unit transfer. An ordinary powered detector measures a response after amplification. Its two electronic marks do not certify two payments from an isolated optical store. Spectral calibration also has to cover the light the device could really use. In the design a tenfold slower clock and recovery, or increasing the allowed stray action from 0.00001 to 0.001 unit per launch, removes the guaranteed gap.

The geometric picture has earned a restriction on one proposed mechanism. It still assumes the size of each payment. The quantum benchmark needs the occupied mode, its excitation number and the detector response. It remains the shorter calculation. These are mathematical bounds and simulations. There is no new laboratory observation or evidence of an extra time direction.
