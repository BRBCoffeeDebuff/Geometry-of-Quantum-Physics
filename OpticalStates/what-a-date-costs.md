# Can the geometry of time explain a fixed detector payment?

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Previous guide](what-silence-costs.md) · [Replay](#replay)

**A pair of moving pointers explains how an event can leave a readable date. The cost of keeping time leaves the payment undetermined.** Two devices can preserve exactly the same wave distances, clock spectrum, date readings and average gain while giving different amounts on every reported launch.

## The picture worth keeping

Start one pointer three spaces behind a line and a second pointer at zero. Both advance one space per tick. Before the first pointer crosses the line, show blank. Afterwards show the gap between the pointers. At tick three it reads three. At tick five it still reads three. The motion itself preserves the date.

![Two moving pointers and the energy needed for different levels of accuracy](pairedshift.png)

In [59Y](pairedshift.md) the pointers are waves. Their starting positions can be uncertain. The first wave sets the waiting distribution, and the second sets the chance of a wrong date. Ordinary quantum mechanics gives the same answer by shifting the two position coordinates and squaring the amplitudes. The relative-position picture explains in one line why the record lasts. It still needs a rule for preparing each wave.

## Three ways to tell time

| What the experiment supplies | What a report actually tells us | Cost and limitation |
|---|---|---|
| A new empty memory cell on every visit | The cell number gives the date. | [59T](markcell.md) conserves the specified energy at every visit. Somebody has to advance the cells. |
| A known stopping tick and a single continuing state | A moving mark gives its age. Subtract that age to recover a date. | [59U](tickprice.md) gives a sharp leading cost proportional to the square root of the check rate for scalar exponential continuation. It cannot write a fixed date directly. |
| An autonomous motion and the same display at each check | The device gives its own date. It may get it wrong. | [59V](lastingdate.md), [59X](wrongdate.md) and [59Y](pairedshift.md) give the least leading cost for a regular waiting law. With nonzero accuracy it grows in proportion to check rate. |

A still display can hide a great deal of motion. For a closed, pure-start device ten possible first dates require [at least 65 dimensions](datememory.md) when every date can occur and it must stay correct through tick ten. Eleven visible answers include blank. Reversing a newly written mark leads to a blank, while reversing an older one leads to a mark. That difference forces hidden states to be distinct. A finite device can later erase the record or recur.

## A number that looks like a quantum of action

Take a fixed run duration. Let $h$ be the tick duration, $q$ the probability of any report, and $c$ the fraction correct among reports. Count the mean launch energy above the floor of the autonomous generator. For a regular waiting law on a fine grid the minimum satisfies
$$
\frac{h\,\langle E-E_{\min}\rangle}{q}\ \longrightarrow\ \hbar F(c).
$$
Here $F(1)=\pi$, $F(0.95)\approx2.33453$ and $F(0.70)\approx1.21762$. The [lower bound](wrongdate-proof.md) needs only the first reading. The [construction](pairedshift-proof.md) keeps the same reading through the horizon. The screen must use the same projective inspection each time. The formula covers the probability in the earliest and latest bins tending to zero and the stated smoothness condition for attainment. A pattern restricted to every other tick fails that condition.

This quantity multiplies the energy of the whole clock by a chosen time resolution and divides by the report fraction. It is an **ensemble bound**. The conversion to joules already uses $\hbar$. Neither the price of a single detection nor a new value of Planck's constant follows.

## Try to break the proposed connection

Equip the first pointer with a source holding three units and an empty receiver. At the line one design gives the receiver two units. Another divides the possible receipts equally between one and three units. In each case the source keeps exactly what is left.

![The total spectrum and mean gain agree while the possible individual payments differ.](paidclock.png)

[59Z](paidclock.md) constructs both interactions with a single time-independent generator for each device. A rotation within the same total energy maps the complete histories into each other. It leaves the initial state, timing readout and every angle on the orbit unchanged. Applying the rotation throughout a harmonic surface also preserves its squared-gradient cost. Yet the local energy reading distinguishes the devices. This is the obstruction to selecting a fixed payment by a global distance alone.

An engineered test could read energy on each launch and keep silent trials. With a report rate of 63.2%, an indicator of a one- or three-unit gain has mean zero in one device and 0.632 in the other. [The test design](paidclock-check.md) gives a 100-launch comparison with a calibration allowance. The devices are ordinary quantum constructions. No departure from quantum mechanics or evidence of an additional physical time direction is implied.

## Where the explanation stands

The geometry earns its place for the unchanged date. Two translating positions are easier to visualize than conditional amplitudes. The full prediction still requires the prepared wave profiles, a unitary generator, a rule for probabilities, a local energy observable and calibrated inspection times. A conventional calculation already uses those same inputs. A geometric reformulation has not removed the need for them.

The symmetry argument says where a stronger explanation must add physics. Specify **which local interactions can actually transfer energy**. An arbitrary rotation mixing the two stores might then be forbidden. Test whether a simple local exchange law predicts a fixed amount without inserting a single excitation, a special energy gap or a threshold as an input. Count the energy still in the clock and the cost of restoring a record separately. [Continue with 60A](../RESEARCH_PLAN.md).

## Replay

~~~sh
python3 -B OpticalStates/verify_dates.py
~~~

The [isolated replay](verify_dates.py) reproduced 13 tables and seven figures byte for byte under Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8. The random-unitary controls in 59X use seeds $5930+N$. Each study links its literature screen, pinned source, derivation, controls, data and proposed instrument check. The [research record](README.md#replay) gives the pinned environment. The failed uniform-polynomial argument in [59V](lastingdate-proof.md) and broken controls remain in the record.
