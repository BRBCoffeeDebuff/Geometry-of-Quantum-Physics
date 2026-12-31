# Can the shortest history tell us which detector fires?

[Plan](../RESEARCH_PLAN.md) · [Previous result on wave currents](currents-and-order.md) · [Reproduce these nine studies](README.md#replay) · [Project tour](../ONE_PULSE.md)

**A shortest history can describe several different experiments.** The result depends on what the boundary carries, how fast the history runs, and whether the apparatus can compare phases. Here is one example where a shortest path predicts too little and another where a phase measurement recovers a missing answer. These are mathematical and simulated results. There are no new laboratory data.

## An honest 70/30 test

Put 70% of the power in a steady component and 30% in one that turns once. Compare different stages coherently in a device that sorts harmonics. When the turn is uniform the meter reports only zero and one, in that ratio. The simplest calculation is to read the two Fourier coefficients and square their magnitudes.

Now move through **the same loop** at a varying rate. Keep the loop as short as possible for its geometric phase, and keep the least squared slope of its disk filling at its minimum. Those two geometric requirements still allow this result.

| Continuous coherent meter | Zero | One | Other shifts | Average shift label |
|---|---:|---:|---:|---:|
| Uniform | 70% | 30% | 0 | .30 |
| Retimed | 80.8% | 12.288% | 6.912% | .30 |

![Two shortest loops have different distributions of readings](phaseedge.png)

A mean and a length can hide a broad distribution. This is a different apparatus from the [original central sweep](../PhaseRouting/README.md). Here .30 appears in the wave we supply and in the phase it accumulates. There is no hidden channel race.

**What works?** Average the square of the speed around the loop and keep the phase reference steady. At its minimum only two adjacent integer shifts occur. Each extra unit above that minimum bounds the outside probability by half a unit, in the dimensionless convention of [43Q](phaseedge-proof.md). The entire argument fits into the observation that $k(k-1)$ vanishes for integer $k=0,1$ and is at least two otherwise. The discreteness of $k$ came from a periodic meter. A classical rotor angle alone would allow continuous angular momentum.

An [eight-path version](phaseedge-check.md) is a useful laboratory test. Several physical harmonics reach the same output, so the finite prediction is 7.135% outside the two ports. Count all eight outputs. With calibrated bias below .71346 percentage points, five or more exterior readings in 177 independent trials favor the specified retimed law over invariance. Standard interference already predicts this result.

## What the boundary can store

Imagine a heat map on a disk with the measured signal fixed all around the rim. Let the interior settle until the sum of squared slopes is as small as possible. Fast wiggles fade close to the edge. The same mathematical operation has different meanings for different boundary signals.

| Data on the boundary | What the minimum gives | Information still needed |
|---|---|---|
| [Accumulated light waveform](../ActionScale/boundary.md) in real time | Pulse action with a calibrated normalization | Source state and physical readout |
| [Phase winding](foldcopies.md) on a filled ring | At its minimum, an equivalence with independent copies for specified operations | A separate clock resolves the energy difference |
| [Controlled state vector](phasebill.md) as a function of angle | Mean absolute shift of the meter | A reference phase between branches |
| [Projector onto each state](phasebill-proof.md) on a rotation orbit | Mean absolute difference of two independent shifts | The underlying distribution can remain ambiguous |

For instance, one ring can look like two identical copies if controls and readout follow the same double winding. An independent energy meter can separate them. Small imperfections have a [bound for fixed control sensitivity](foldbound.md). If only the energy can be measured, [both original and retimed energies](foldenergy.md) can certify convergence. The estimate can be too conservative in practice.

This is a mathematical form of boundary reconstruction. The depth of the disk labels smoothing. There is no evidence here for extra travel time, a shortcut for light, physical storage on the disk or gravitational duality.

## What a distance misses

There are two kinds of curvature in this calculation. One concerns how [internal rotations compose](framecurve.md). Another concerns [the states a pulse prepares](pulsecurve.md). Under the local current hypotheses in [43H](lowbands.md), curvature of the pulse surface at the blank measures how strongly a second excitation is suppressed. One spin harmonic gives curvature 3, two give 1.5.

Is that enough to explain repeated excitation from geometry alone? We weakened the assumptions in stages.

* [43N](signedcurve.md) gives two devices with the same distances between **every** pair of preparations, identical Gaussian laws in every direction and identical level energies. One permits a positive double step that the other forbids.
* [43O](phasepair.md) keeps even the phase accumulated along **every continuous closed control path** equal. Comparing three separately prepared states still distinguishes the devices. The direct comparisons can leave the surface traced by turning the knobs.
* [43P](phasebill.md) gives a simpler test on the finite spin examples. Three equally spaced coherent control paths sort the two mirrors perfectly at the prescribed strength. A single uncontrolled phase winding can swap the decision at a chosen port. The phase reference is a physical part of the experiment.

## How much did we explain?

**Proof.** Boundary minimization, curvature and control interference give conditional identities and sharp limits. The retiming example disproves a sufficiency claim.

**Simplicity.** The clock arithmetic and the integer inequality each replace a longer computation. To predict an individual meter distribution from a known pulse, conventional Fourier analysis is still shorter. The geometric explanation has value when comparing families of waves or identifying which physical inputs matter.

**Physical difference.** None established. The tests above distinguish preparations, readouts and assumptions within conventional physics. The register, phase protocol and quantum probability rule enter explicitly. An action scale, irreversible record, general interactions and a complete account of spacetime remain open.

**[Follow-up · One receiving port and the right odds](oneport.md)** considers several phase turns together. A prescribed common turn fixes one unit of signed shift. Minimizing the sum of absolute shifts then selects exactly one port. A single basis can still hide an arbitrary change of the weights. Testing all input bases constrains the preparation to be linear, under an explicitly assumed coherent register and squared-norm rule.
