# 40C · Does a less efficient meter always lose the same fraction?

[Fixed pair](drive.md) · [Prior work](adjust-protocol.md) · [Proof](adjust-proof.md) · [Computation and test](adjust-check.md)

**No. A less efficient meter can listen to a stronger part of the photon.** The earlier wave shapes were chosen for an ideal instruction that reacts to every first-level excitation of the sampled oscillator. For a meter that reacts only some of the time, those shapes leave room for more false signals within the allowed budget. Change the shapes to take advantage of it.

Keep the same cubic photon, time window and one allowed signal per 10,000 empty launches. Count success only on a photon launch when the apparatus signals and the **whole** outgoing line is empty.

![Joint success before and after changing the weights, and relative performance at smaller blank rates](adjust.png)

|Receiver with two linear probes|Initial shapes|Retuned shapes|Mean added line energy after retuning|
|---|---:|---:|---:|
|Gaussian, exact removal rule up to scale|2.60%|5.28%|21.50|
|Best exact rule up to scale|3.31%|6.25%|33.21|
|Gaussian with weaker coupling|4.26%|7.45%|5.70|
|Narrow ring, shape 16|7.41%|10.79%|12.14|

All four rows use the smooth family with exponent 1/2. Changing that exponent to 3/4 raises the ring result to **11.08%** and the energy to 17.13. Energy is measured in $\hbar/\tau$ per launch, with $\tau$ the pulse duration. The [full calculation](adjust-data.csv) includes misses and blank trials.

## Where the restriction bites

**No single simultaneous push of this kind can exceed 11.37%** at the stated blank budget, even with extra probe weights, entangled equipment and any final joint measurement on that equipment. The [unrestricted instrument](budgetline.md) allowed within the same window can reach 21.37% with a finite-frequency choice. This difference tests a physical restriction on the instrument inside ordinary quantum mechanics. It is not evidence of new physics.

## What disappears in the limit?

Suppose a meter responds only one eighth as often as the ideal one. Let its chosen wave accept eight times as many first-level excitations from a blank. At very low background, the meter can recover almost the same fraction of photon successes that it lost. The reason is in the [shape of the spectrum](adjust-proof.md). The leading rate is proportional to the blank allowance times a power of its logarithm. The factor of eight cancels outside the logarithm. Its effect inside becomes proportionally smaller and smaller.

This convergence is slow. Both success rates end up near zero. The growing oscillation frequencies and the energy delivered to the line are real costs in the model. The next question is what survives if we constrain that energy as well.
