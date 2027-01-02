# 71Q · Why a work meter misses the vacuum zero

[Index](README.md) · [Prior work and test design](workzero-protocol.md) · [Program](workzero.py) · [Data](workzero-data.csv) · [Echo](workzero-echo.csv) · [Sector mixing](workzero-mix.csv) · [Trials](workzero-trials.csv) · [Replay](README.md#replay)

**If the scale under a suitcase adds the same amount before and after a trip, the extra weight cancels when you measure the change.** It can add a different amount on the next trip. A meter of changes will still miss it.

The two [vacuum backgrounds](vacuumzero.md) differ in just this way when the field's scale label stays fixed throughout an experiment with a fixed averaging region. A phase experiment has the same limitation if both arms experience the same background. Give the offset to one arm alone and it becomes visible. This last step adds a physical interaction to the meter.

![A common offset preserves work probabilities. A conditional offset changes interference.](workzero.png)

## What the comparison holds fixed

Assume an actual decomposition into sectors labelled v, with initial probabilities held fixed. All controls, memory, records and disturbances preserve the sectors. This is an extra premise beyond polynomial moments. At fixed resolution and for the same finite-volume test, the difference between scalar and central subtraction in 71P is $Z(v)=\mu_\epsilon(v-1)$ times the integrated spatial weight, in energy units. There is no infinite total-energy offset in this comparison.

In any fixed sector write the generator in inverse time units as $K_v(t)$ and the alternative as $K_v(t)+z_v(t)I$. A specified energy-to-rate calibration converts Z to z. It may depend on v. Variation of Z and variation of a physical excitation gap are different hypotheses. Assume existence of the unshifted propagator and integrability of the rate shift.

$$
U'_v(t_2,t_1)=e^{-i\int_{t_1}^{t_2}z_v(t)\,dt}U_v(t_2,t_1).
$$

Differentiate to check the sign. The two density-operator channels agree, including any memory that shares the same scalar term on its entire space. Interspersing identical measurement instruments therefore gives identical probabilities for each outcome string by induction, including feedback, misses and stopping times. Integrating over v preserves equality. This includes controls that learn v from some other feature. It does not include reading out the shifted energy value directly. Changing the sector preparation, for example by reweighting a thermal ensemble, also falls outside this result.

## Two work measurements and one false shortcut

For an initial and final energy measurement within a sector, let $p_{ij|v}$ be the probability of a transition from level i to j, with degeneracies treated by spectral projections. The projectors within that sector are unchanged. For a meter reporting only the energy difference,

$$
W'_{ij|v}=W_{ij|v}+Z_f(v)-Z_i(v),\qquad
\chi'_v(u)=e^{iu[Z_f(v)-Z_i(v)]}\chi_v(u).
$$

Thus a cyclic apparatus with the same endpoint offset has exactly the same work distribution, including its tails. This also explains cancellation in a work interferometer comparing the two orders of an energy phase and a drive. The phases for the common offset occur once in each history. If a control changes the resolution or the integrated window, a reference-dependent endpoint term need not cancel. One must independently establish the energy of the control and its coupling. Calling a change in the numerical zero extracted work would assume that very coupling.

For fixed smearing, the commutator of the shift with every sector-preserving field observable vanishes. Hence an inference from the field response to an externally prescribed background perturbation, via the [stress commutator](workzero-protocol.md), is blind to that shift. A dynamical metric sourced by the stress has a separate equation and is outside the argument.

## A decisive control

Prepare two equal coherent arms. Run the same qubit drive on both. A phase $\phi_v$ on both leaves the probability of return to the plus output at one. A phase on only one gives $(1+\cos\phi_v)/2$. The latter term in the joint generator is $z_v |1\rangle\langle1|\otimes I$, which fails to commute with the arm mixer. Choosing $\phi_v=\pm\pi/2$ gives one half even with unequal sector probabilities. An ordinary optical phase shifter produces exactly the same signal.

Another way to lose invariance would be to combine the two different sectors coherently. Preparing their equal superposition and measuring the same superposition after opposite phases gives $\cos^2\phi$. This requires both preparation and readout across the sectors. The assumed superselection rule specifically denies that operation. This [broken control](workzero-mix.csv) is retained to delimit the theorem.

## Checks and assessment

Three noncommuting pulse stages, energy levels $0,v$ and initial probabilities .71 and .29 give the [full transition table](workzero-data.csv). We switch the drive off at each endpoint. Separate integrations of the shifted equations agree with matrix exponentials to $3.1\times10^{-13}$ in the tighter run versus a worst $9.7\times10^{-6}$ at loose tolerance. [Joint arm matrices](workzero-echo.csv) implement the two interactions directly. At 200 independent launches, reject equal arms below 150 plus returns. With .02 probability bias in either direction, Hoeffding bounds each error by $e^{-2(200)(.23)^2}<6.47\times10^{-10}$. The [simulated sample and binomial tails](workzero-trials.csv) use seed 71017. Include losses and phase drift in that independently established bias.

This is established energy-reference invariance applied separately in each sector. No sample size overcomes exact equality of the two work laws. The demonstration tests arm calibration. No universal action or departure from ordinary quantum mechanics follows.
