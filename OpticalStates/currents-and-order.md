# What can two wave directions tell us about each other?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](field-and-echo.md) · [Research log and replay](README.md#replay) · [One pulse through the project](../ONE_PULSE.md)

**One number links three questions.** If two controls act on a wave, can their order matter? Can two readings made in separate intervals have correlated squares, even with zero ordinary correlation? Can the same excitation be prepared twice? In a class of ideal traveling quantum fields, the answer to each can be obtained from the same measured strength. At its two extremes we can also identify the whole vacuum theory of the measured fields.

This is a mathematical implication with numerical checks. We have no new laboratory data. Both extremes and everything tested between them have conventional quantum realizations.

## A picture before the mathematics

Think of two controls that separately seem to add signed pulses. Try the first, then the second, then the negative of the first and finally the negative of the second. A pair of independent shifts cancels. Two rotations can leave a change. For instance a half-turn of the second control can turn the attempted subtraction of the first pulse into a second addition.

![Four successive controls can undo each other or leave an excitation](twodrives.png)

In our [worked example](twodrives.md) both alternatives give exactly the same bell-shaped vacuum noise at **every fixed analyzer angle**. Both have the same energy limit. With the four specified operations the independent fields return the blank with certainty. The spin currents do so with probability $e^{-1/2}$, about 61%. The rotations take place in an internal space. They do not turn the ray of light in physical space.

## Where the time geometry enters

Draw the sensitivity $f(t)$ of the receiver along the edge of a half-plane. Extend it over the sheet at the smallest possible cost in squared slopes. The value is
$$
 A(f)=\min_{F(t,0)=f(t)}\int_{y>0}|\nabla F|^2\,dt\,dy
 =\int |p|\,|\widehat f(p)|^2\,\frac{dp}{2\pi}.
$$
This is our [precise time-space minimum](../ActionScale/boundary-proof.md). It can describe the action of a wave when the boundary is the primitive of the power-normalized signal. With a receiver weight as boundary it describes vacuum noise. With **the product of two receiver weights** on the edge it describes the leading disturbance when their order changes. This is the boundary construction relevant to our holography program. It gives neither a physical bulk coordinate nor a shortcut for light through spacetime.

## What has to be supplied

We start with quantum states in a common positive Hilbert space, a unique vacuum, positive excitation frequencies, sufficiently regular fields and a strong locality rule. Two observations on disjoint portions of the traveling waveform must commute. Ordinary relativistic causality by itself does not ensure that rule for two successive measurements in a material device.

For each component separately, the energy of the **averaged signed waveform** must fit within the excitation energy. The [precise hypothesis](meanpower-proof.md) covers every superposition formed on the vacuum by up to two frequency-limited field insertions of that component. Two ordinary laser shots do not test this premise. It replaces an assumed scaling law and a specified noise process. The energy-to-frequency conversion and absolute gain remain calibrations.

1. [42Z](shortcomm.md) shows how a bound on very short probes forces one component to be a Gaussian current. [43A](halfalgebra.md) gives a different route using a cut and bounded local operations. [43B](meanpower.md) gets the short-probe bound from energy accounting.
2. [43C](twodrives.md) breaks the inference from Gaussian components to independent waves. [43D](mixedprobe.md) finds what one more response can teach us. [43E](separated.md) shows how to estimate it without overlapping the two readings.
3. [43F](repeatline.md) finds a ceiling. [43G](maxpair.md) proves what reaching it forces, initially using a stronger energy assumption. [43H](lowbands.md) **removes that extra assumption**. The same frequency argument bounds every fixed number of operations. A possible hidden zero-frequency component is why we need locality across channels.

## Three ways of seeing the same number

First remove linear correlations by a real change of the two coordinates and calibrate equal variance. Use the convention $\operatorname{Var} J_i(f)=\gamma_* A(f)$ with $\gamma_*=1/(8\pi)$ in these units. In general coordinates the invariant fraction is $\rho=b/(8\pi\det\Gamma)$ for a nonsingular covariance coefficient matrix $\Gamma$ and [mixed coefficient $b$](mixedprobe-proof.md). It lies in $[0,1]$.

| Record | Prediction under the stated assumptions | What the apparatus must do |
|---|---|---|
| Probability of leaving the blank after four weak operations of common strength $s$ | Leading term $s^4\rho\gamma_* A(fg)$ | Apply the specified generators with reversed signs on a stored waveform, then resolve the entire blank |
| Product of squared readings in separated windows | Excess above Gaussian contractions is $\rho$ times the [spin-current integral](separated-proof.md), strictly positive for $\rho>0$ and nonnegative nonzero weights in separate intervals | Integrate each signed signal before squaring and record both on each preparation |
| Squared norm after two identical circular insertions | Fraction $1-\rho$ of the free prediction for the [one-pole pulse](repeatline-proof.md) | Implement and calibrate the insertion on the vacuum and the excited sector. Its norm alone is not a click probability |

These predictions have different practical uses. The chosen [strong drive](twodrives-check.md) discriminates two specified devices with 74 trials under its design assumptions. Measuring the exact weak coefficient is harder. The [separated layout](separated-check.md) gives an excess of just .00827 for perpendicular spin currents. The engineered [double preparation](repeatline-check.md) has an explicit readout and incorporates its own restrictions on allowed transitions. None of the trial counts certifies an exact endpoint.

## What the two extremes mean

* At zero the normalized components are independent free currents.
* At one their changes of order generate a third direction. Repeating the brackets closes on three directions with the usual level-one spin current algebra. This fixes all ordered vacuum moments on the cyclic sector. A different pulse can still allow a second excitation.
* In between, identical fourth moments can conceal [different third preparation records](maxpair-check.md). Two examples agree through fourth order but give zero versus $2/81$ probability of three successes. The ambiguity occurs arbitrarily near the maximum.

## How much was simplified?

For the general pair the low-order description needs the measured covariance matrix (three real entries before normalizing) and one order-sensitive number. It relates several experiments without separately fitting them. At either extreme it identifies a familiar current theory. If the device's internal generators are already known, conventional oscillator or spin algebra gives the predictions with much less work. The value of the longer proof lies in discovering what forces the algebra and what is still underdetermined.

We have assumed quantum states, locality, a particular energy constraint and the meaning of a measurement. We have yet to explain why a source realizes a particular algebra, why action has a common quantum, how an irreversible outcome is selected, or how the internal and spacetime geometries are physically connected. The [next assignment](../RESEARCH_PLAN.md) asks how much of the measured interaction can really be interpreted as curvature.

## Reproduction

The [nine-study verifier](verify_currents.py) uses a temporary directory. Starting from [972eff9](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/972eff9cd25a2691e8ea1aed1f74370396c202c2), the [cumulative record](README.md#replay) links each literature protocol, result, solver and data. Run from the repository root with the versions listed there.

~~~sh
python3 -B OpticalStates/verify_currents.py
~~~

The replay on 30 December 2026 UTC reproduced 45 CSV tables and nine figures byte for byte. It verifies the calculations of this sequence, with no independent peer review implied.
