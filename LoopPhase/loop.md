# 29A · What does a closed loop buy?

[Research plan](../RESEARCH_PLAN.md) · [Prior work and test](loop-protocol.md) · [Proof and failures](loop-proof.md) · [Reproduction](README.md)

Push a wave to the right, then up, then undo the pushes in the same order. Its two components are back where they started. Compare the branch that took the trip with a reference that stayed behind. A fringe can show how much area the trip enclosed. Reverse the journey and the fringe shifts the other way.

**The area gives a way to calibrate an energy step. It cannot tell us that any individual reading comes in steps.** For that distinction we have to leave some energy in the wave, so in separate runs we give it just one push.

![A four-push loop encloses area .90. Three open-push distributions share the same mean and vary greatly in their individual readings.](loop.png)

## Worked example

The two knobs move the arrow in slightly different directions from the markings on the instrument. A unit turn of the first moves it by $(1.2,0)$ and the second by $(.5,.75)$. The loop between them encloses .90, which here gives .90 radians of relative phase. On fresh runs the average energies for the first push, the second push, and their sum are 1.224, .690625 and 2.934625 in independently calibrated energy units.

Write the mean as $\bar E(u)=u^{\mathsf T}G u/2$ for knob settings u. In these units $\kappa$ is the locally measured phase per unit control area. The [calculation](loop-proof.md) gives

$$
G=\begin{pmatrix}2.448&1.020\\1.020&1.38125\end{pmatrix},
\qquad
E_*=\frac{\sqrt{\det G}}{|\kappa|}=\frac{1.53}{.90}=1.70 .
$$

Shear the coordinate grid, change both knob scales or reverse either axis. This answer stays the same. Dividing by the angular frequency gives the action associated with the step **if the step exists**. The energy unit came from the independent balance.

Use a fresh push with mean energy 1.70. Each of these devices agrees on the loop, the rate of rotation and the mean after **every** push.

| Model | What the energy meter reports in units of 1.70 | Chance of zero | Mean of $\cos(\pi E/E_*)$ |
|---|---|---:|---:|
| Quantum oscillator in displaced vacuum | Integer with Poisson weights of mean 1 | .367879 | +.135335 |
| Classical wave with an area-sensitive phase reference | Exactly 1 here, varying continuously with the push | 0 | −1 |
| Quantum oscillator with a hidden two-state meter | Either zero or twice the oscillator reading | .683940 | +1 |

The last example uses a stationary spectral measurement on a larger apparatus. It even gives the same answer on immediate repetition. A meter that agrees on every average can be wrong about the amount in a single event. The classical example supplies its own phase transport law. Neither countermodel claims to reproduce every other experiment in quantum physics.

## How far the proof goes

In conventional quantum mechanics a displaced ground state has Poisson occupation weights. The energy spacing is put in as $\hbar\omega$. In the reverse argument we assume the full composition law for quantum displacements, a rotating clock with a prepared ground state, the probability rule and an energy meter. The composition law is much stronger than any finite collection of closed fringes. A known theorem then gives the oscillator and any additional systems that the pushes leave untouched.

If the energy meter gives a definite reading at each accessible clock level and its spectral measurements keep states within the prepared space, a quadratic **mean law over a range** forces exactly the spacing above. The hidden meter violates that preservation requirement. A second failure is subtler. [Three perfect mean calibrations](loop-finite.csv) still allow an ordinary sharp meter with level 4 at **4.24**. The assumed form of the whole mean curve did real work.

For the ellipse one needs three mean coefficients, one phase slope and one clock frequency. The inference uses two real coordinates per push and no fitted probability shape. Standard oscillator theory uses the same calibration plus the usual identification of energy and frequency. Geometry makes the calibration independent of knob coordinates and locates two hidden assumptions. It has not reduced the number of physical premises needed to explain a recorded event.

## Test one held-out setting

Use a single long-lived resonator with two independently calibrated linear drives, a separate phase reference and a ground-state reset. Measure the two signed interference quadratures after small closed rectangles against a bypass, including reversed and zero-area paths. Control reference drift, drive nonlinearity, pulse ordering, phase wrapping and imperfect closure. Measure clock rate by following a weak wave. In independent preparations estimate G using a calibrated energy balance. Bound the mean law over the relevant range. A convenient device that internally multiplies an assumed photon count by $\hbar\omega$ would be circular as a test of spacing.

In the held-out run push once, let a calibrated absorber collect the energy and retain every reading. For each trial compute $\cos(\pi E/E_*)$. This bounded quantity distinguishes even and odd steps without rounding. At exact calibration its conventional mean is $\sum_n(-1)^n e^{-\mu}\mu^n/n!=e^{-2\mu}$ where $\mu$ is the mean occupation. The table uses $\mu=1$. The classical and hidden alternatives agree with that mean energy. Other distributions can imitate a single cosine score.

**Numerical design, conditional on calibration.** Assume the independent intensity and spacing ratio $\epsilon/E_*$ both lie in $[.99,1.01]$ at the held-out setting. The ordinary mean score is the real part of $\exp[\mu(e^{i\pi\epsilon/E_*}-1)]$, between .132588 and .138137. The continuous alternative scores at most −.998006. The hidden doubling alternative scores at least .997996 using $\cos x\ge1-x^2/2$ and $\mathbb E n^2=\mu+\mu^2$. Require at most .02 further absolute bias in the mean, including loss, dark readings, missed trials scored zero and nonlinearity. For example, without other errors a sufficient condition on mean absolute energy error is $.02 E_*/\pi$ by the slope of the cosine. Calibrate with independent injections and blank runs. Single-step calorimetry at this precision may be impractical.

At one predeclared setting, reject the ordinary sharp-meter prediction outside the stated interval enlarged on both ends by $.02+\sqrt{2\log(200)/n}$. For **49 independent trials** this gives approximately $[-.35245,.62318]$. Hoeffding's inequality bounds size by .01 and gives at least .95 power against each named alternative. The trial count excludes calibration effort and presumes the bounds hold. The [other intensities](loop-energy.csv) are numerical checks only. A discrepancy would challenge this model of drive, preparation and readout. No measurement is reported.

## Decision

Keep the phase calibration as a geometric diagnostic. A compact phase and a classical transported angle still permit continuous work. The full quantum premises explain the clock levels, with the energy and record assumptions exposed. The loop is in wave-component space. It does not establish a path that minimizes travel time for light, a gravitational boundary law or an irreversible detector mechanism.

[Analytic appendix](loop-proof.md) · [Loop data](loop-data.csv) · [Truncation controls](loop-cutoff.csv) · [Code](loop.py) · [Figure](loop_plot.py)
