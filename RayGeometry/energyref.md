# 34O · Why a dense clock can still miss part of a pulse

[Research record](README.md) · [Prior results](energyref-protocol.md) · [Proof and checks](energyref-proof.md)

A [light pulse](budget.md) reaches the receiver at its original time or one time unit later. The receiver has to recognize the original every time. How often must it also accept the shifted pulse? This time we close the receiver to outside timing signals. Its decisions must respect total energy, including its clock.

**A clock with only discrete energies cannot push false acceptance below 58.61% for this pulse.** This holds even if it has infinitely many levels, they are arbitrarily close, and there is no limit on the mean energy. An unrestricted projector would reach 35.35%.

## What is missing?

The pulse has a 36.79% probability of energy zero. The rest of its energy distribution is spread continuously. In the quantum state these parts have a relative phase. A receiver can use that phase only when alternatives have matching total energy.

If the signal is vacuum, the possible combined energies all lie on the clock's lines. If the signal supplies continuous positive energy, the probability of landing **exactly on any of those lines** is zero. The two parts therefore cannot interfere inside any energy-conserving comparison. Only their separate contributions are available. Measuring the remaining continuous part as well as possible gives the 58.61% floor.

A clock with a continuous energy band can bring both alternatives to the same total. It can then recover some of the missing phase information. The distinction here concerns the energy spectrum of a quantum reference, not the number of marks printed on a clock face.

![Discrete and continuous reference energies give very different acceptance floors. Binning total energies before calculating the allowed interference can make the discrete clock look more capable than it is.](energyref.png)

## Try to break the result numerically

Use a reference with mean energy 16 times the mean signal energy. Give it equal probability on 2,049 lines from 0 to 32, or a uniform density over the same band. Both reference states are coherent superpositions in their energy basis. The exact comparison within matched totals gives [60.41% for the lines and 38.31% for the band](energyref-data.csv).

A calculation that mixed all energies in the same bin before testing compatibility gave **38.28%** for lines spaced by 1/16 and bins of the same width. It almost erased the difference. The [refinement study](energyref-bin.csv) shows the problem. Permitting a joint measurement to mix different total energies changes its physical capabilities. Reporting a number rounded to fewer digits does not supply such a coupling.

## What about finite line widths?

A perfect mathematical line is an idealization. There is a [version with measurable tolerances](energyref-width.csv). Suppose at least 99% of the reference energy **probability** lies within a set of intervals of combined width 0.01 in the chosen energy units. This refers to the outcome distribution of an energy measurement, not to the portion of average power in those intervals. In that case the floor is still at least 56.59% for perfect acceptance on the original. If up to .001 of originals are rejected, it is at least 51.93%. Independent timing signals and a measurement that fails to conserve total energy can also invalidate the bound.

## An instrument check

Supply independently prepared signal and reference with a calibrated relative launch time. Use an autonomous comparison, with a stable final report that can be read without a time-dependent choice. Count attempts classified as matches, rejections or unresolved. Characterize the signal's energy distribution, including its vacuum weight, and the reference spectral concentration independently. A local oscillator, synchronized control pulses, a triggered gate or a final time-dependent measurement may import an additional clock. Include these in the model. A continuum of reference energies is useful only with suitable coherence and coupling.

For the ideal discrete-reference test, require zero false rejections in **5,296 original launches**, counting unresolved originals as failures. In **11,775 shifted launches**, include unresolved trials as possible acceptances. With independent trials and at most .005 absolute adverse bias in the shifted comparison, a shifted acceptance fraction below 0.518670 challenges this combined model at joint risk below .01. Use the [full cutoff](energyref-test.csv). This rule allows rejection of .001 of originals in the underlying probability model. The finite-width example above would use 0.499328 instead, conditional on the stated independent spectral calibration. If those calibrations are themselves statistical, their errors require a share of the risk budget. Do not choose a threshold after looking at the results.

**Interpretation.** These are theoretical limits and numerical comparisons. Constructing arbitrary operations inside an energy sector may itself be difficult. This test differs from [34N](reference.md), which conserved excitation number and allowed an external timing basis. The boundary picture fixes the ideal overlap. The stationary quantum receiver adds a constraint on which phases it can ever compare. Neither calculation demonstrates a deviation from quantum mechanics.
