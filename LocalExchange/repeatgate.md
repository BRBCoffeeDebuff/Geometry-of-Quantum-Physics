# 84O · Two launches and every click pattern

[Index](README.md) · [Prior work and test design](repeatgate-protocol.md) · [Program](repeatgate.py) · [Data](repeatgate-data.csv) · [Settings](repeatgate-settings.csv) · [Masks](repeatgate-masks.csv) · [Joint records](repeatgate-pairs.csv) · [Precision](repeatgate-trials.csv) · [Replay](README.md#replay)

**Use a pair of launches and compare their entire records.** In one arm hold the programmed pitches fixed across the pair. In the other choose them independently. Even with the same count rates on each launch, the patterns agree about 56% of the time in the first arm and 31% in the second in this design.

An empty window is a record. So is a window in which several channels fire. The left and right pictures group the latter together for display. The statistic uses every individual pattern.

![Two predicted joint click tables, retaining no-click, center, individual ports and multiple readings. Numbers are percentages.](repeatgate.png)

**Limit of the idea.** An electronic memory replaying the previous record can also give high agreement. Even an exact match to the whole table cannot by itself establish a physical memory in light. The comparison asks whether the two uses of a specified apparatus behave as programmed.

## Apparatus and ordinary prediction

Use a local, number-conserving four-mode network implementing the forward unitary of [84K](sharingpair.md) at dimensionless duration 512. Program its measured one-input column from [this fixed set of 256 settings](repeatgate-settings.csv). These settings form a finite design distribution. There is no need to infer a hidden configuration from a detection. At each trigger inject a fresh independent mixture of 0, 1 and 2 photons with probabilities .06, .93, .01 into the central mode and vacuum elsewhere. Take independently characterized matched temporal modes. Read all four outputs including the center. Block assignment is randomized and each pair draws a new list index uniformly with replacement. Within the fresh arm the second index is independently drawn, even if it happens to match. Restore the same input ports and empty the network between launches.

Use four threshold detectors with efficiencies .78, .75, .70, .80 in center-first order, dark probabilities .0001, .0002, .0001, .0003 per fixed 10 ns gate. Trigger gates on the source clock, count multiple ports within a gate as coincident, and separate launches by at least one microsecond and longer than independently verified recovery, transit and reset times. These are proposed design parameters. The duration 512 supplies no conversion to nanoseconds. Monitor timestamps and late or missing hits, keep every source trial. No remote settings occur in this local test.

For a number state in a single input, expand the transformed creation operator to that power. The output occupations have the multinomial law with probabilities $q_i$ from the one-input column. Independent detection with probability $\eta_i$ and additive independent dark hits gives the probability of silence on every detector of a set $A$:
$$
 Z(A)=\prod_{i\in A}(1-d_i)
 \sum_{n=0}^2 P_n\left(1-\sum_{i\in A}\eta_i q_i\right)^n.
$$
Here $d_i$ denotes a dark probability, distinct from a programmed frequency. For an exact hit set $M$ the probability is $\sum_{B\subseteq M}(-1)^{|B|}Z(M^c\cup B)$ by inclusion-exclusion. This includes multiple photons landing on one threshold detector. [Same-gate anticorrelation experiments](repeatgate-protocol.md) already test single-photon statistics. This comparison uses two separate gates.

Write $r_s$ for the 16-vector of probabilities at setting $s$. The joint pattern tables for repeated and fresh programming are
$$
 C=E_s r_s r_s^\top,\qquad F=\bar r\bar r^\top,\qquad
 \Delta=\operatorname{tr}(C-F)=E_s\|r_s-\bar r\|^2.
$$
Thus $C-F$ is positive semidefinite in this model. This is the familiar [conditional independence calculation](repeatgate-protocol.md). Equality of one-shot distributions is automatic, even with loss. The [84M score](metervariance.md) equals the repeated probability of **different single-port** labels with an ideal input and reader, counting the center separately. Full pattern agreement is a different, easier measurement under contamination.

## Predicted records and controls

| Probability | Repeated | Fresh |
|---|---:|---:|
| No click in a given gate | .302390 | .302390 |
| Exactly one detector in a given gate | .697089 | .697089 |
| Multiple detectors in a given gate | .000521 | .000521 |
| Exactly matching masks across the two gates | .564548 | .312961 |
| Two distinct single-port readings excluding center | .014292 | .264369 |

[Every single mask](repeatgate-masks.csv) and [ordered pair](repeatgate-pairs.csv) are retained. Bits 0 through 3 denote center and ports 1 through 3. In the ideal one-photon case multiple detectors in one gate have zero probability, and agreement changes from .45429 to .97082. The small differences from a full simplex average are expected from the finite programming list.

* Redrawing on both arms or using vacuum alone gives zero excess, up to roundoff.
* If a detector hit in the first window cannot fire in the second, the excess falls to .000754. The empty second fraction in the repeated arm rises to .7751. Looking only at detected pairs would hide the failure.
* A faulty reader that uses fresh programming but replays the first mask on half the repeated-arm pairs gives excess .34352 with unchanged one-shot distributions. By tuning the replay fraction to $\Delta/(1-\operatorname{tr}F)$ it matches the nominal excess exactly. Even the full joint distribution can be imitated by drawing the first pattern from $\bar r$ and the next from $C_{ij}/\bar r_i$ given the first pattern $i$ of positive probability. This is a mathematical alternative with explicit memory.

## Precision and falsification

Preselect 512 independent pairs per arm, 2,048 launches total. Subtract the two empirical agreement rates. For independent pairs and a total independently verified bound .02 on model and systematic shifts in the contrast, a two-sided 95% allowance is
$$
 h=.02+\sqrt{\log(40)/512}=.10488 .
$$
This is Hoeffding for the signed difference of two means of bounded indicators. Reject the specified repeated-versus-fresh model if the estimate lies outside [.14671,.35647], using the unrounded [design values](repeatgate-trials.csv). Under the same error budget an excess above .10488 rejects the zero-excess control. The preselected contrast is the sole primary test. The pattern diagnostics do not supply additional nominal 5% decisions.

To validate the allowance separately, measure the source number distribution, detector efficiencies and dark windows, use phase-resolved weak probes of the four transfer amplitudes, vary separation to assess afterpulsing and recovery, and record reset failures, clipping and spill between gates. Bound the total variation errors of the two joint distributions by calibration with their sum at most .02, or enlarge the design allowance. A finite-confidence calibration requires sharing the overall error probability with it. The .02 assumption has not been validated experimentally. A rejection challenges that joint apparatus model.

[Replay](README.md#replay) uses seed 8415 for the list and 8416–7 for direct generation of 200,000 pairs per arm. The direct check draws photon numbers, paths, detector successes and dark events individually. Largest marginal discrepancy across 512 entries is 4.20 standard errors. The smallest doubled binomial tail is .00531 before any multiplicity adjustment. Halving the pulse integration step changes the largest checked individual population by .0000152 and the contrast by less than $2\times10^{-7}$. This is a deterministic design calculation and simulations, without empirical evidence.

**Decision.** The predicted signal is large but conventional and vulnerable to reader memory. Next try independently permuting the physical outputs before each reading, then undoing those permutations in analysis.
