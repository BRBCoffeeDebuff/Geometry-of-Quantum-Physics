# 78G · The same path to the same receiver

[Index](README.md) · [Prior work and test design](samerow-protocol.md) · [Program](samerow.py) · [Data](samerow-data.csv) · [Full routing](samerow-full.csv) · [Enumeration](samerow-tables.csv) · [Examples](samerow-witness.csv) · [Row errors](samerow-leak.csv) · [Controls](samerow-controls.csv) · [Samples](samerow-samples.csv) · [Trials](samerow-trials.csv) · [Replay](README.md#replay)

**Count to seven by adding pairs.** Each of ten optical paths occurs in two settings. An answer written in advance for that path will therefore contribute either zero or two marks across the seven settings. Seven settings with one mark apiece would require an odd total. At least one setting has to go wrong.

This is the [1996 state-specific proof of Cabello, Estebaranz and García-Alcaine, Eqs. 10–19](https://arxiv.org/pdf/quant-ph/9706009#page=4). The practical issue here is whether each repeated path can deliver precisely the same wave to the **same physical device**. Four devices suffice, even if they behave differently.

![Each two-digit path name appears twice in the same physical column. The left table gives photon probabilities. The right table shows a prewritten answer missing setting 8.](samerow.png)

Read **17** as the path shared by settings 1 and 7. It goes to C both times. The numbers beside each path on the left give the ideal one-photon probabilities. A dash means a real output which is dark for that particular photon state. Record those outputs as well. On the right, turning on 17, 25 and 34 gets six settings right and leaves the last one blank.

## Two explicit models

* **Photon.** Prepare one excitation in the four spatial modes with amplitude vector $\psi=(0,1,-1,0)/\sqrt2$. The two populated paths have opposite phase. The apparatus chooses uniformly among seven real orthogonal transformations, implemented as lossless optical mixers. For a unit row $u$ the probability of the corresponding receiver reporting is $\eta|u\psi|^2$, where $\eta$ is uniform end-to-end efficiency. The four rows form a basis, so their probabilities sum to $\eta$. All other trials are blank and no simultaneous marks occur ideally. The table has no fitted angles. The calculation uses only normalized projections and conservation of norm.
* **Preassigned responses.** Commit the pulse and all shared and private randomness before the choice. A repeated supported row arriving at the same physical receiver has the same binary answer in both possible settings. Private draws can be coupled by using the same seed for the same local input across alternative settings. Any model that supplies such a joint table qualifies. The responses may depend arbitrarily on the waveform and receiver, with correlated causes, memory of previous trials and no monotonicity. The requirement excludes knowledge of which other rows are present or a joint output selection based on the complete basis. It is **stronger** than equality of observed probabilities across two settings.

A success is exactly one mark, on a supported path. Any additional mark, guard-only report or blank is a failure. Let $b_e$ be the preassigned bit for a scored ray. Summing the supported marks in the seven possible settings gives $2\sum_e b_e$. If every setting succeeded this would be seven. The independent setting choice gives
$$
 \Pr(\text{success}\mid\text{past})\le6/7.
$$
Guards need no predetermined answers because any guard mark can only spoil a success. Correlating the ten bits does nothing to this argument. The right panel attains the bound. The identical numerical limit in [78F](softlamp.md) comes from different assumptions and geometry.

## How to wire it

Use the [table of integer row vectors](samerow-data.csv), dividing each by the square root of its listed squared norm. The original basis labels 6 and 9 are omitted in the state-specific argument. Every other basis is included in full. The unused rows complete each transformation. Even the sign of each scored row is repeated. Match the propagation delay, mode profile and phase convention too. An intensity-only receiver would need less.

Draw a graph with settings as vertices and the two-digit names as edges. A device can take only one row of a given basis. Thus all edges assigned to that device must have disjoint ends. One device can cover at most three of the ten edges on seven vertices. Three devices would cover only nine. The four columns in the figure prove sufficiency. In the full nine-setting construction a device can cover at most four of eighteen edges, so at least five are needed if every row must retain its address. A [five-label assignment](samerow-full.csv) supplies the upper bound, with one device idle per setting. These are counts for simultaneous measurements with fixed addresses, not claims of minimal quantum dimension.

## How to defeat the argument

* Swap 78 and the unscored row 89 only at setting 8. Program receiver D to respond to 78 while A does not. Keep 17, 25 and 34 on as before. This fixed receiver-dependent table now succeeds on every launch. A software permutation after recording cannot restore the physical hypothesis.
* Small errors can matter even when the device label stays fixed. With fixed real incident amplitudes $(1,4,16,64)$ the eighteen row powers are all distinct. A detector can select narrow bands around the three wanted powers. Mix rows 78 and 89 through an angle $\theta$ only in setting 8. The power in 78 has derivative twice the product of those two nonzero amplitudes at zero. Thus for arbitrarily small nonzero angles a **new** narrow band can select the changed row alone. The program demonstrates perfect imitation down to $10^{-10}$ radians, choosing the response bandwidth afresh for each example. This refutes a uniform tolerance based solely on matrix distance. It does not show that a particular fixed laboratory counter resolves infinitesimal differences.
* A device that learns all four rows can directly sample one of them with the Born probabilities. This copies the observed single-port marginals in both occurrences and the entire ideal record. No joint table of the required kind follows. Discarding the blank setting would also make the six-setting strategy appear perfect.

## What would have to be measured?

Keep the raw four flags, gate and random setting for each launch. Calibrate photon purity, losses, double emission, recovery, dark marks, timing and simultaneous readout. Split coherent probes over the four paths and interfere each output with a reference to check complex row equality across all admitted modes. Test switching transients, setting leakage and response near the finest observable changes. To claim robustness one needs an independent bound on how those differences affect marks over the admitted preparations, or exact shared hardware that enforces the required identity. Unknown discontinuous receivers with unrestricted preparations defeat any purely instrumental precision argument. Mere agreement of port histograms cannot certify the hidden response table.

With .005 total harmful probability per trial conditional on previous gates, use $6/7+.005$ for the upper ceiling and $.95-.005$ for the photon floor. **Reject at 1,814 or more successes out of 2,048 scheduled launches.** The upper binomial tail under the ceiling is .000855, and the miss probability at the protected photon value is below $1.2\times10^{-25}$. Bound adaptive trials as in [78D](dimonce.md). Reserve .001 for joint calibration failure, bringing the cumulative prospective allocation from 77S through 78G to .026. The striking nominal power depends on a strong systematic bound. The earlier optical experiment discussed in the [screen](samerow-protocol.md) used fair sampling and a different statistic. It does not establish these detector specifications.

## Replay and decision

Run **python3 LocalExchange/samerow.py** in the [recorded environment](README.md#replay), seed 78007. The program checks all nine integer Gram matrices, the seven normalized optical transformations, exact rational projections against amplitude propagation, and both the receiver columns and the setting ends of the coloring. It enumerates 1,024 supported tables, 34 with six successes and none with seven. The seven table examples each miss a different setting. An initial input check caught the preparation ray 69 being counted among the ten tested rays. Its two bases are excluded by the original construction. The saved program enforces that distinction. Separate simulations use up to 262,144 launches and 100,000 count batches.

This known parity argument is shorter than the continuous optimization and needs neither identical receivers nor independent noise. It transfers the burden to **identity of a physical response across different settings**. It does not give a mechanism for a fixed quantum of action. Next ask if retaining every label and blank can detect the model below the sole-count efficiency threshold.
