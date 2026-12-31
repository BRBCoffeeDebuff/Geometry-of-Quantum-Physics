# 35L · Can time geometry say how much reaches a detector?

[Assumptions and literature](curvature-protocol.md) · [Proof](curvature-proof.md) · [Numerical record](curvature-data.csv)

**Two limits on what a wave can reveal force equal energy amounts under a specific clock and detector model.** We can get there without assuming photon numbers or specifying how brightness fluctuates. We still have to explain why a detector measures the energy that turns the phase, and what sets the common unit of action.

## A puzzle with two units of light

Suppose a pulse carries two units of energy on average. Cut out a small part of the beam and ask how often that part receives anything at all. Now divide fresh pulses equally and watch how much the difference between the two halves fluctuates.

* If the pulse arrives in many small pieces, the small tap lights up too often.
* If it arrives in a few large lumps, the two halves see big swings.
* If both effects are bounded by the same wave calculation, the only possibility is equal units.

This picture of pieces is what comes **out** of the argument. We start with a row of energy readings. We make the same demanding assumptions as in [the four-cell experiment](refine.md). Swapping equal cells does not change the statistics. Grouping them in pairs agrees with using a coarser instrument, however far we subdivide.

![At mean energy two, the regions allowed by grouping and by the two wave bounds touch at a single point. Two fixed laboratory contrasts distinguish three models.](curvature.png)

## Where the time drawing comes in

Compare two drawings using [the minimum slope cost of a sheet](../RayGeometry/route.md). Take a single color. Measure action using a calibrated constant $a$. The candidate energy unit at angular frequency $\omega$ is $a\omega$. Assume the drawing gives the correct mean absorbed energy in these units.

First divert a tiny fraction of the wave to a blank input. The squared distance grows in proportion to that fraction. Suppose a detector which was silent on the blank cannot respond more often than this squared distance allows.

Next delay the left half a little and advance the right half by the same amount. Small phase shifts cost the same action times the squared angle. Suppose the preparation cannot become distinguishable any faster than this second drawing allows. The speed of change probes the fluctuations of the difference between the two clock energies. We must separately identify these fluctuations with those of the **measured** energy difference.

In the plot, the green region passes both upper bounds. Elementary averaging puts the readings above the blue curve. They meet at one point. At that point every independently separable amount has size one. The [proof](curvature-proof.md) also quantifies how errors relax the conclusion.

## What a laboratory could test

Use a source calibrated to mean two units, an empty auxiliary input, and fresh independent launches. In one setting send an eighth of the light to an energy meter. Count any positive reading. In the other, put a coherent control in a balanced superposition. One choice applies opposite shifts of one eighth of a period to two equal arms. The other applies neither shift. Recombine **the control** and record its minus output. A common delay can keep both physical paths causal.

| Preparation or bound | Nonempty tap | Minus output |
|---|---:|---:|
| Two units every time | 23.44% | 25.00% |
| Equally often zero or four units | 20.69% | 18.75% |
| Three pieces of size ⅔ | 33.01% | 17.52% |
| One double amount | 12.50% | 50.00% |
| Upper limits from the assumptions | 25.00% | 30.84% |

The first two rows both pass. The geometry here leaves the distribution of the total open. The next two each break one comparison. These controls specify the phase turned by each amount. They are hypothetical alternatives, not predictions for standard monochromatic photons.

The [fixed test](curvature-test.csv) uses 1,932 tap launches and 308 control launches, with .003 bias allowance per probability. It tests two upper limits. Passing two finite comparisons cannot establish the exact local bounds or the conditions at arbitrarily fine resolution.

## The failure that matters most

Give two moving marks the same clock phase. Let one deposit half a unit and the other one and a half, with the difference supplied or absorbed by auxiliary hardware. The tap and the control reproduce the first row **exactly**. The mean squared energy imbalance rises from 2 to 2.5. Independent calorimetry catches the mismatch. The case is in the [battery row](curvature-data.csv).

For ordinary quantum optics the prediction is short. Every monochromatic quantum carries $\hbar\omega$ and a single occupied input gives binomial sharing conditional on number. The converse above connects the time ruler to equal amounts with weaker information about the source. It has made the physical link to the clock more visible. It has not explained the numerical action scale, a unique outcome or irreversibility.
