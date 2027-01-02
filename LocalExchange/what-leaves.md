# What comes out when light leaves a mark?

[One pulse](../ONE_PULSE.md) · [Plan](../RESEARCH_PLAN.md) · [Proofs and replay](README.md) · [Previous guide on thermal switches](what-raises-a-mark.md)

Imagine that a flash enters a small box. A moment later the box still contains energy. Did light write something in matter, or is the light just taking a long time to get out?

We found a way to separate those questions. First collect the returning light. Then ask how much energy each returning photon has lost. Finally change a phase at the source and predict how often the mark should appear. Everything here is a calculation or simulation. There are no laboratory results.

## A full box can be a delay line

![How many resonances are needed to keep energy in the box?](tailcount.png)

Send light for one unit of time and wait one more. With [one resonance and a fixed entrance](holdpulse.md) at most a quarter of the input can remain. To see why, suppose a loaded box retains half its energy over a unit of time. At best it can also pick up half the incoming pulse over that time. That leaves one quarter after the wait. Try making the entrance wider and you gain on filling but lose on keeping.

With [two resonances](tailcount.md) a flat pulse can leave 40.55% inside after the wait. With enough resonances the fraction can approach one. Yet in every one of these examples, if you wait long enough **all the energy comes back out**. Taking a shorter journey through spacetime would not explain these delays. They are properties of the receiver and the pulse.

## Let the returning photon pay

Give the material a low and a high state. Crossing a certain link raises it. For energy to balance, the outgoing light must lose the same amount. A [well-known way to do this](redexit.md) is Raman scattering, in which the light returns at a lower frequency.

A useful failure came first. A wave arriving from far away with no overlap on a permanent bound state cannot acquire such overlap under the same fixed Hamiltonian. Letting changed matter **and a traveling photon** share the final state removes that obstruction. The outgoing light can also carry information about when the pulse arrived.

Here is the energy account for one version of the link. The initial mean is 2.661 in calibrated units.

| Where the energy goes | Mean per trigger |
|---|---:|
| Light sent back without writing | 1.184414 |
| Light transmitted after writing | .126635 |
| Energy held in the mark | 1.349951 |
| **Total** | **2.661000** |

A lit display holds 2.25 units in this example. The mean is lower because only about 60% of launches write. This is a design choice. In a related example, halving the gap and keeping the rates fixed leaves the activation probabilities unchanged. Geometry alone has yet to explain why a particular gap exists.

## A circle makes a prediction

A delay of one tick rotates the phase of each color by a different angle. A color that makes one additional complete cycle looks the same under this test. Wrap the frequencies around a circle, starting at the frequency just sufficient to pay the gap. One turn is one cycle per tick.

Suppose the source can send five mutually distinguishable versions of the pulse, each one tick later. A simple way is to place the five colors at the vertices of a regular pentagon. Their arrows cancel for the first four delay comparisons.

If the material accepts three of those colors, the least leftover energy comes from the first three. Think of the outgoing costs as 0, .2 and .4. Each color has one chance in five, so together they cost .12 per launch. Real propagating bands start slightly above zero. [The proof](fewturns.md) shows that no rearrangement of the spectrum can beat .12 at 60% success under these five-delay assumptions. It also shows when that picture fails.

* Make **all** integer delays distinguishable, and [the minimum rises to .18](turncost.md). Five good calibration points alone cannot establish this stronger premise.
* Change the success rate to **50%** with the same five delay checks. The five equally spaced colors give .08. A less regular arrangement with six colors achieves less than .079.

Now take two consecutive versions of the light. Put them into a coherent sum, then reverse their relative sign. The three cheap colors lie near one another on the circle. Their waves tend to reinforce one setting more than the other.

**A test using just the material readout on the new runs.** Independently verify the four input overlaps to .002, the activation rate to .600 ± .002, and a capped leftover energy of at most .13 per launch on successful exits. Under the stationary contact assumptions, [a checkable inequality](fivefringe.md) forces at least **47.49 percentage points** between the two settings. This holds without assuming a pentagon or knowing exactly which colors the device accepts. Measuring the remaining energy on earlier calibration runs makes the phase prediction testable.

## What a device would have to do

![Two small side resonances reflect two narrow sets of colors. The other three cross the link.](sidepair.png)

The [fixed chain model](sidepair.md) has two side resonances that send the high colors back. A photon crossing the main link flips a material bit. The predicted mark rates are 92.27% and 27.72%. A proposed comparison uses 12,000 launches per setting and includes every trigger. The required independent calibration is likely harder than counting the marks. A small drift of the resonances is enough to spoil it.

This construction dispenses with a timed shutter. It requires a source with narrow spectral bands, two side modes, extended paths on both sides, a bit with a known energy gap, a specific interaction and a stable record. The proof uses a conservative wait of one million ticks. The exact bit-flipping rule is a physical assumption.

## Where the end-to-end explanation stands

The same Fourier geometry used to describe [a boundary and its timing](what-a-boundary-predicts.md) helps organize phase histories here. It turns a few measurements into a prediction that does not need a fit of the whole receiver. It does not establish that a physical holographic boundary chooses an outcome. Conventional quantum scattering gives the same results with the same input amplitudes and calibrated contacts.

The biggest remaining assumption is at the start. We sent **one photon** into a device with **one bit**. The construction can explain how their energies balance. It cannot explain why one excitation or a definite record exists. The [next assignment](../RESEARCH_PLAN.md) keeps the single-photon calibration and changes the number of incoming excitations.

### Scope of the checks

There were six proposed decisions, one each in [66G](holdpulse-protocol.md), [66H](tailcount-protocol.md), [66I](redexit-protocol.md), [66J](turncost-protocol.md), [66K](fewturns-protocol.md) and [66L](fivefringe-protocol.md). [66M](sidepair-protocol.md) checks feasibility of the last one. The sum of the six false rejection bounds is below .00000374 plus calibration risks under the stated assumptions. This allowance covers those tests only. Frequency scans, deliberately broken controls and optimization meshes are diagnostics. All counts are simulated.
