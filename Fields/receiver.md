# 26I · What a single oscillator can hear

28 December 2026 UTC · [Research record and reproduction](README.md) · [Prior work and frozen comparisons](receiver-protocol.md) · [Proof and numerical checks](receiver-proof.md)

**An oscillator can listen for a particular wave shape. It also remembers part of its own starting state.** In a simple model of a receiver attached to the end of a line, we can calculate both contributions exactly. The two pulse designs in [26H](sensitivity.md) cannot be collected exactly by this receiver with bounded controls, even at reduced strength. A simpler pulse works. Trying to erase the last trace of the starting state with that pulse radiates increasingly large amounts of energy.

![Earlier, stronger coupling reduces residual displacement but increases outgoing energy on an empty line](receiver.png)

## A geometric test before building anything

Imagine tapping the line gently at different moments during the listening window. Each tap changes the final position and momentum of the receiver. Use these two changes as the coordinates of an arrow. Draw the arrow for each possible tap time.

* The **direction** must turn forward wherever the arrow has length. A wave pattern that asks the arrow to turn backward for even a short interval is impossible for this receiver. Flipping the sign of the coupling reverses both components together. It cannot reverse the direction of turning.
* The **signed area** swept out by the arrow, in normalized units, tells how much of the receiver's original phase space has been replaced by the incoming wave. At finite integrated coupling, some always remains.
* At the end, the line through the arrow must settle to one direction. In the earlier filters the stretched time $s=\log[(1+t)/(1-t)]$ keeps running forever as laboratory time $t$ approaches 1. The arrow becomes tiny but keeps turning. An ordinary bounded oscillator runs out of time.

The last test rules out both the single Gaussian and the five-component example as exact targets of this apparatus. It leaves their performance as ideal mathematical filters intact. It also leaves open how closely a real receiver can approximate them.

## A working example

Listen from $-1$ to $1$ in pulse-time units. Let the arrow rotate at three radians per unit time and let its length follow $(1-t^2)^3$, with the normalization in the [derivation](receiver-proof.md#4-finite-comparison-and-incident-quantum-noise). Use an initial oscillator at its lowest energy. With the switch set for 1% residual **area**, 10% of any initial displacement survives. This is a linear combination of signals. It says nothing about detecting 99% of incident photons.

| Predicted quantity | Empty incoming line | One 26E photon |
|---|---:|---:|
| Variance of first final quadrature | 0.56513 | 0.87663 |
| Variance of second final quadrature | 0.46866 | 0.56457 |
| Mean excitations above ground | 0.01690 | 0.22060 |

A free ground-state oscillator has variance 0.5 in each normalized coordinate. The single photon has mean energy one in units of $\hbar/\tau$. A mean excitation is an ensemble moment. A counter, threshold and irreversible record would require more physics.

With **no incident photon** the switch supplies about 1.356 energy units. About 0.051 stays in the oscillator. The outgoing wave carries about 1.089 from the initial oscillator fluctuations and 0.216 from incoming field fluctuations. The time-dependent controls pay for this increase. With no coupling it vanishes. With an initial classical state exactly at rest and no classical wave, the deterministic oscillator stays at rest. With classical random inputs the same linear equations transfer their fluctuations. The vacuum inputs and their normalization here come from ordinary quantum theory.

A concrete failure matters for calibration. Keeping the coupling pulse but leaving the spring fixed preserves the area. It changes a measured displacement of 0.502 to 0.559 in the [driven control](receiver-ode.csv). The area alone cannot certify a matched waveform.

## An experiment that could reject the receiver model

Use a calibrated low-loss line with one standing receiver mode. Set the spring and coupling independently from the proposed readout using ringdown and phase measurements. In the empty-line setting, prepare randomized balanced positive and negative unit displacements in the direction that should become the first final axis after the known free rotation. Read a single quadrature per run, alternating measurement settings in randomized blocks. Half the difference of the two sign means estimates the surviving component. The predicted pair is $(0.10,0)$, with the seed phase fixed as in [§4](receiver-proof.md#4-finite-comparison-and-incident-quantum-noise). A receiver that entirely replaces its state gives $(0,0)$. Both classical and quantum linear dynamics predict the same means for the specified finite switch.

Predeclare 12,800 independent launches per component, split equally by sign. With independent Gaussian readout noise of total variance at most 1 per launch, verified on separate calibration data, each statistical half-width is at most $2.242/\sqrt{12800}<0.020$ by a two-sided Bonferroni rule for 95% joint coverage. Add 0.005 absolute systematic allowance to each. Reject the stated implementation if either prediction falls outside its interval. Include every launch. If saturation, phase drift, changing losses, finite line bandwidth or missing data defeat the error budget, report an inconclusive test. A seed displacement can leak directly into electronics. Run an uncoupled reference and a phase-reversed preparation to check it. The vacuum work and photon variances are separate predictions and require independent broadband calorimetry and state preparation. This sample calculation tests neither.

## What survives

The area test is a short geometric explanation for a real restriction on a particular linear wave receiver. Its ordinary derivation uses the determinant of the two-coordinate oscillator propagator. Both accounts have the same field, two oscillator coordinates, two prescribed functions, initial state, time and energy units and output calibration. The geometric picture saves an inverse search over functions. It supplies no additional observations over the conventional derivation.

For this family of matched switches, the work grows as the residual area to the power $-2/7$ for very small residuals. This is **not a universal price of quantum measurement**. The power is tied to how the pulse starts, to a specified oscillator frequency and to a line with arbitrarily high frequencies. The [failed numerical method and correction](receiver-proof.md#7-numerical-challenges) show how a grid can misstate the cost. All results are calculations or proposals. We still assume a quantum field, an action scale, prescribed controls and a readout. There is no evidence here for a path that light minimizes in an extra time dimension.
