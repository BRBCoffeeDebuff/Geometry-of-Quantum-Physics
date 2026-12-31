# 32O · When one turn really does count

Imagine a ladder of seats. Exactly one electron sits on each rung below a line. Give every seat a shift up by one rung. A new occupant appears above the line. Where did that electron come from? With a finite row there is an empty seat at the bottom. In an ideal calculation the row goes down forever and we count relative to its filled part. A real source must supply the charge.

A voltage can do more than shift each seat. It can mix their occupants in waves. One turn of its phase still gives **one net electron** at the ideal edge. But two above the line and one vacancy below also give one net electron. Even measuring the mean work and every voltage harmonic power cannot rule that out.

![Two voltages and the harmonic grids they produce](leviton.png)

## Read the picture

Mark each time of a cycle on a circle. At that mark write the position of the driven phase arrow. Fill the interior by averaging neighboring positions, as in a steady temperature map. This gives the two warped grids above. The signed area covered counts the net change in units of one disk. A second number, the cost of stretching the grid, counts the mean total of electrons and vacancies. The first grid preserves little angles. It does the least possible stretching in this precise energy sense. The second does more. It can leave a vacancy. The cost formula works even when there is no visible fold.

* At width parameter .6 each drive costs 1.0625 energy spacings on average. A always adds one clean electron. B produces an extra electron and a hole together on **12.96%** of ideal runs.
* Suspect the negative part of the orange drive? Set the parameter to .3. Both voltages now stay positive throughout. The pair probability in B is still .81%.
* With no electrons initially the same phase creates none. With just eight seats filled the first drive puts .999718 electrons above the line on average and leaves exactly as much missing inside the row.

The [proof](leviton-proof.md) puts the conventional calculation beside the geometry. The former multiplies the occupied orbitals by a unit phase and counts crossings. The latter uses the same one real phase function and no new fit parameters. It makes the **unique family of clean pulses** easy to see. Both accounts need the sharp filled edge, exclusion, linear dispersion, a specified coupling and the quantum charge and energy units. The auxiliary surface is a reconstruction from boundary data. It does not explain why matter has these properties.

## What an instrument would record

Conceptually prepare independent copies of the discrete chiral ladder, impose A or B in random balanced order, then measure all eight occupations immediately below the reference edge. A gate reports if at least one vacancy is seen. Keep silent gates. With .90 detection and an independent .001 false report probability the rates should be .001 and .1174905. Calibrate empty and filled orbitals, spectral leakage from deeper levels, phase waveform and temperature separately. Thermal vacancies, a shallow sea and transitions during readout could mimic the effect. Require a combined contrast bias at most .01 before testing. With 2,048 independent preparations per setting, a contrast B minus A above .06 rejects equal true vacancy rates. The two-sample Hoeffding bounds are .00598 for false rejection and .01196 for missing the specified effect. These use $\exp(-n d^2)$ for deviation $d$ of a difference of two independent means. A contrast at or below .06 also challenges the calibrated ideal prediction with that miss bound. These are conditional design calculations. An open conductor's partition noise can test the mean excitation count, but a period of continuous current is not an independent discrete copy.

## Reproduce and decide

Run the [receiver replay](README.md#replay). [Numerical projection](leviton.py) integrates the voltage using a Fourier primitive and separately an adaptive time solver. It forms both off-diagonal blocks, diagonalizes their occupation matrices and uses a restricted no-hole determinant. [Checks](leviton-data.csv) include a shifted pulse, reverse orientation and .8 held out. All discrepancies were below $10^{-9}$. [Refinement](leviton-step.csv) separates sampling, orbital depth and disk integration. Four radial nodes noticeably underestimate the cost. [Finite strip](leviton-finite.csv) and [synthetic counts](leviton-test.csv) use the [fixed comparison](leviton-protocol.md). No laboratory data.

**Decision.** Retain the disk as a simpler explanation of minimal excitation in an already quantized system. Retire the inference from one turn and fixed mean energy to one clean excitation. Now ask what the same turn produces in the oscillations of the electronic density. A count of electrons and a count of wave quanta may disagree.
