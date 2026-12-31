# 32Y · A gradual cutoff still allows an interference test

[The previous test](ratepurity.md) assumed a perfect line between the waves a receiver can see and those it misses. Replace the line with a ramp. The first 60 harmonics are blocked. Each of the next eight steps adds one eighth to the collected fraction of power. The receiver then takes everything.

A single observed quantum can now share a frequency with a lost one. The useful simplification survives. After picking the one visible quantum, the hidden wave depends only on how much energy is left. [The same table of amplitudes](purity.md) still works with new weights.

![A gradual response and the resulting coincidence test](ramp.png)

## How much calibration is enough?

For this example take the error in collection probability at each frequency, divide it by the harmonic index and add the absolute values. Call that total $D$. The weights arise because the mean number of quanta in harmonic $j$ at any sufficiently high fixed grade is $1/j$. A two-percentage-point leak at harmonic 40 plus a five-percentage-point loss at 100 spends .001.

If at least 82% of launches give exactly one collected quantum, the proof gives the following conservative limits. Assume two independently prepared copies and 90% detector efficiency **after** the interference splitter.

| Allowed response error $D$ | Upper bound on purity of collected singles | Minimum opposite-output coincidences per attempted pair |
|---:|---:|---:|
| 0 | 56.71% | 11.789% |
| .001 | 64.44% | 9.685% |
| .003 | 83.94% | 4.376% |
| .010 | 100% | 0% |

At .010 the method loses its power to reject. This does not demonstrate that the wave could be pure. A second difficulty is more basic. A calibration on a finite list of frequencies cannot by itself establish the error across an infinite ladder. A prepared maximum energy would make a finite calibration sufficient. Otherwise independent evidence on the high frequencies is needed. A constant unmodeled loss continuing forever already defeats this particular error guarantee.

## What to measure

Use independent copies of a source that adds exactly one electron over a filled edge without vacancies. Mix each harmonic with a separate vacuum mode using the calibrated response. Register zero, one or multiple collected quanta, preserving coherence within the single sector. Use independent launches for the single-rate estimate and pairs for the balanced-splitter experiment. Record opposite-output coincidences per **attempted pair**, including zero for either failed input. Test the actual response with single-frequency and paired probes, characterizing the number herald, thermal background, mode mismatch, coincidence window, dark reports, losses and recovery separately. A correlation between the two sources can imitate pure singles.

The [primary comparison](ramp-protocol.md) assumes $D\le.001$ and another .001 absolute bias per rate after collection. With 524,288 single launches and 524,288 independent pairs, reject the joint source and apparatus model if singles exceed .824 **and** coincidences fall below .09285. The [same two-case argument](ratepurity.md) bounds false rejection by .000080. The [simulated control](ramp-test.csv) replaces the source by a fixed pure single mixed with silence at the nominal best grade's report rate. Its miss bound is .000386, including adverse bias. This calculation presupposes the stringent calibration. The gap is between two preparations within conventional quantum theory.

[Proof and range of validity](ramp-proof.md) · [Receiver code](ramp.py) · [Certificate](ramp-certificate.csv) · [Binomial check](ramp-check.csv) · [Altered profiles](ramp-state.csv) · [Replay](README.md#replay)

**Decision.** A gradual transition can be handled exactly by recalculating the leftover energy weights. The model still needs the frequency response as input. The all-frequency calibration requirement can be expensive or impossible. Next investigate whether a measured energy budget can replace that requirement on the unseen tail.
