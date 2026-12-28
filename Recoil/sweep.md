# 28J · The sweep rules out this measurement

[Plan](../RESEARCH_PLAN.md) · [Prior work and frozen comparisons](sweep-protocol.md) · [All-duration proof](sweep-proof.md) · [Independent checks](sweep-data.csv)

Three fresh sources each pass the same receiver. The last example used three pulses exactly on resonance. Return instead to the project's original frequency sweep. Can we adjust the passage times until a phase hidden from every pair gives a positive three-party score?

**No. The proposed analyzer fails even if we give up hiding the phase.** For the specified sweep and any three durations its expected score is below −.010. This holds even with independent phase plates on each register. The instrument is looking for a particular pattern of signs that these pulses cannot produce strongly enough.

![Two comparisons. Without an extra conditional phase the best sampled score stays negative. With the extra sign it becomes positive for a range of last durations and phase settings.](sweep.png)

This is a result about the reach of one preparation and one analyzer. The [28G theorem](robust-proof.md) says a positive score certifies genuine three-party entanglement. Many entangled states give negative scores. Whether the swept registers are entangled has to be resolved some other way.

## What changed in the laboratory model

The resonant rotations in [28I](hidden.md) can arrange equal and opposite interference contributions. The frequency sweep changes their magnitudes and adds phases. Each launch sees a different coupling if another excitation already entered the receiver. A phase plate on just one launch rotates both contributions together and cannot repair the mismatch.

A useful failed control shows which extra operation matters. Flip the sign of the outgoing wave **only when both early sources transferred**. This is a coherent two-register gate. It leaves every count probability unchanged. It can change the entanglement and therefore cannot be admitted as a harmless local phase convention. The receiver remains untouched. For durations $(3.5,3.25,10.5)$ the numerical predictions are

| Operation | Mean with no last plate | Mean at the common last angle 1.358614 rad | Best mean over last angle |
|---|---:|---:|---:|
| Sweep alone | −.440015 | −.318110 | −.289118 |
| Additional conditional sign | −.284646 | +.097607 | +.097607 |

Compare the [resonant example](hidden.md), which needs no such gate and gives +.114983. The two pulse families use different controls. Equal numerical values of an integrated coupling angle and a duration do not specify the same experiment.

## Why every duration is covered

The first pulse determines two amplitudes, one for staying and one for transferring. Allow **any** such pair of unit total probability. The three-party score is bounded above by a quadratic polynomial in their magnitudes. Only the last two durations set the coefficients. The bound is negative if a two-by-two matrix passes three scalar inequalities. The [proof](sweep-proof.md) checks those inequalities with integer enclosures in 3,266 rectangles. A separate rotating-frame estimate covers arbitrarily long pulses. The estimate is sufficient, with no claim that −.010 is the sharp ceiling.

We first asked a more complicated question about pair data. That line of work is worth keeping because it exposed the failed premise. The [initial restriction](sweep-pairs.md) forces the second and last durations into two small regions where the needed interference has the wrong sign. The [later calculation](sweep-proof.md) removes the pair assumption entirely. Drop the five-setting pair experiment for this purpose.

## What was checked independently

Use the quantum variant in [28B](bright.md) at exact frequency degeneracy $d_i=.5$, with two equal links, two empty oscillators and one excitation in each fresh source. Keep each column together with its source. There is no reset or loss during a triple. Only the forward waveform is taken from [Note 12](../PhaseRouting/README.md). The original continuous classical action model lacks this three-register measurement. The reference is conventional unitary dynamics for the same quantum hardware.

* Fourth-order Runge–Kutta propagation used 512 then 1,024 steps. All $160^3$ triples of durations from .25 through 40 by .25 were checked in each version, optimizing the last phase analytically. The largest [ordinary value](sweep-grid-0.csv) was −.081124 at $(1.75,1.5,11)$. With the [conditional sign](sweep-grid-1.csv), 4,429 grid points scored positively, with a peak +.097607. Both resolutions agreed on these counts and the maxima to $4\times10^{-11}$. These are control settings, not trials.
* Separate integrations of the full occupation matrices and the two-state amplitudes agree within $3.3\times10^{-11}$ on the [reported cases](sweep-data.csv), including durations 1, 8, 32 and 128. The [one-dimensional curves](sweep-curve.csv) used a distinct refinement. The 256 to 1,024 step comparison had a discrepancy $3.25\times10^{-7}$, failing the desired numerical tolerance. The 1,024 to 2,048 change was below $1.2\times10^{-9}$. Neither comparison certifies the continuum.
* If the oscillator coupling, initial state, detuning, waveform, loss model or permitted controls change, the bound must be checked anew. Numerical errors, preparation errors and measurement errors have different roles.

## A narrow experimental test

Use the durations and the **common** plate setting in the table, fixed from simulation. Read the [28G score](robust.md) on every independent triple. Calibrate the waveform, transfer phases, population-dependent coupling and absence of a conditional phase with independent probes. Calibrate the joint readout on superpositions and basis states. Prepare the receiver vacuum before each triple. Retain zero and three transfers, flags and misses. Assume independent registration .92, independent score-sign error .02, zero assigned to a miss, and at most .010 additional absolute error in the measured mean including residual preparation and gate errors.

For the one predeclared unmodified case reject the swept family above

$$
-.010(.8832)+.010+\sqrt{2\log(100)/n}.
$$

A signal as large as the control's +.097607 would need **5,339 triples** for 95% power at one-sided size .01 by the bounded-score Hoeffding calculation. The cutoff is .042702 rounded. This is the sensitivity to an injected fault of that size. A positive control verifies the instrument response and does not falsify the gate-free model. A low reading neither proves the model nor excludes entanglement. No laboratory data were used.

## Decision for the geometry program

The signed exchange in [28I](hidden.md) remains a simple illustration of what boundary measurements discard. The sweep exposes a limit of that construction. We gain a smaller calculation from the geometry of two interfering alternatives. The Hamiltonian and the map to a record are still conventional quantum inputs. No comparison here favors a physical minimum in a time space, fixes the unit of action or explains the selection of one event. Instead of adding a gate to save the proposal, return to the link between a measured phase and the amount transferred.

[Reproduction](README.md#28j--the-frequency-sweep) · [Evolution bounds](sweep_bounds.py) · [Certificate](sweep_cert.py) · [Independent experiment](sweep.py) · [Plot](sweep_plot.py)
