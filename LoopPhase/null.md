# 29F · Subtract the waves before counting

[Plan](../RESEARCH_PLAN.md) · [Comparison fixed in advance](null-protocol.md) · [Proof and checks](null-proof.md) · [Replay](README.md)

Imagine trying to hear a faint difference between two loud recordings. You could measure both loud signals separately and subtract the measurements. Or you could play them together with one inverted and measure what remains. The second method is useful when a small mismatch is easier to measure directly.

Here four optical paths carry the same input wave after zero, one, two or three shifts. Adjust their strengths and signs to nearly cancel at a selected output. Measure **all** the light in that output. Now block all paths except the one with three shifts. Measure again, relative to the same launched power. These two readings answer a question about a different interferometer comparing the order of a shift and a phase plate.

**If the two orders have agreed perfectly through three shifts, the first power divided by the second bounds the dark fraction at four shifts.** No reconstruction of individual phases is needed. With the best combination this ratio equals the squared distance in [29E](reach.md). An imperfect choice can make the limit looser. A fixed combination by itself cannot establish that the distance is minimal.

![With all four arms open the selected port receives 0.144% of the input. The last arm alone delivers 3.133%. The four-arm cost advantage reverses at higher bias.](null.png)

## What changes in an experiment?

For the Gaussian example the two ideal powers give a ratio of 4.5923%. The test with realistic allowances asks a less precise question. Can the true probability of a dark hit at four steps exceed **12.8047%**? We fixed this limit to match the [previous calibration](reach.md). The final challenge is a 30% rate. The following are sufficient numbers of independent heralded photons for one planned comparison, conditional on the apparatus specifications below.

| Measurement | Launches | Required count at the monitored output |
|---|---:|---:|
| Order comparison, each of shifts 1, 2 and 3 | 124,761 each | At most 2 each |
| All four paths open | 868,374 | At most 1,257 |
| Last path alone | 195,067 | At least 5,303 |
| Independent order comparison at shift 4 | 141 | Reject for 31 or more, only after all preceding checks pass |

The total is **1,437,865 launches**. The best of eight planned two-path alternatives uses **11,752,248**, including the same order tests. It combines the three overlaps statistically and avoids the costly separate precision targets of 29E. The two designs have the same false-rejection and power targets. These numbers are upper estimates for particular designs. We have no proof of optimality over all optical receivers.

The result depends strongly on calibration. At 50 parts per million absolute hit-rate bias the four-arm design saves a factor of 8.17. At 150 parts per million it costs 42.64 million launches versus 22.60 million. At 200 parts per million the planned combined reading cannot separate the two required rates even with unlimited launches. [Full comparison](null-summary.csv).

## What the camera must see

The same optical field must arrive in every path up to the intended shift and a scalar attenuation and phase. Each path can have its own unknown scalar. Those scalars must stay fixed when shutters close. With a stable common phase reference the four arms have three relative phases. A phase drift of .12 rad in just one branch spoils this example's precision. Interleaved reference light, arm isolation and reverse propagation through the analyzer can check alignment. The counter must collect every spatial, polarization and temporal component in the selected output.

There is a decisive [failure case](null-fail.csv). Two orthogonal wave shapes fall on the camera. A hologram projecting onto just their sum sees perfect cancellation. The full detector records half the input power. The fourth order comparison sends **all** light to the dark port. A physical interchange of the two shapes in just one combiner path also defeats the inference. A dark pixel is not evidence that the whole wave vanished.

Use a common bypass to measure throughput and a known input in each supported mode to check collection, including blocked-arm throughput. On the two power readings and the separate-overlap comparator assume observed probability within .00005 of 90% of ideal. For training require at least 90% registration of true dark events and a rate at most one per million for ideal darkness. Final total error must be below .005 in probability. Count a hit in a fixed gate even on coincidences. Keep misses as zero and record both exits, other paths, background, multiple emissions and detection times. The [count design](null-cost.csv) includes the inferential calibration runs and all unused exits. It excludes establishing the common source, trusted controls, phase alignment and detector error budgets. No measured apparatus specifications are available. Failing any gate leaves the conclusion open. A high count after passing challenges the assumptions together.

**Assessment.** Optical subtraction has a practical role under unusually good error control. A standard one-photon calculation and classical coherent optics give exactly the same output fractions. The direct procedure reduces the number of calibrated field coordinates needed to obtain a bound. It needs more paths. This use of optical holography neither determines the energy paid by a source nor selects one event. Return to that missing link next.
