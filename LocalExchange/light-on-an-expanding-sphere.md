# Can a moving boundary reveal the wave law of light?

[Plan](../RESEARCH_PLAN.md) · [Previous guide](what-a-clock-distance-gives.md) · [Evidence and replay](README.md#replay)

Imagine a pulse made from three sets of waves. The second set fits twice as many cycles into a metre as the first, the third three times as many. Does that force the clocks of the three sets to run in the same proportions?

**Spatial geometry alone leaves the clocks free.** We found two ways a measurement could pick out equal steps in frequency for equal steps in spatial wave number. One asks how soon the pulse can look different. The other asks what it remembers when viewed on an expanding sphere. The second needs fewer assumptions about possible speeds.

## Start with a picture

Each horizontal bar below represents one set of wavelengths. Its length is known from the spatial structure of the pulse and the speed chosen for the scan. Where the bar sits depends on the unknown rate at which that part of the pulse oscillates.

![Three bars sharing their left ends and three displaced bars. On the right, a small frequency shift escapes a short scan](fronttrace.png)

When we look out along a sphere, waves from different directions contribute together. The angular average can be written as two rotating arrows, one for each end of the bar. Left ends add, right ends subtract. When two arrows turn at different rates, their interference tends to wash out over a long scan.

Start all the bars at one frequency. One family of arrows now turns together. No arrangement can preserve more of this interference on average. To see why, take any two bars of different lengths. At most one pair of like ends can coincide. To do as well as possible, every pair must share a left or a right end. Try switching sides partway through the stack. Two bars will disagree at both ends. The same argument allows a whole continuum of lengths.

Put this in symbols. A bar has ends $\omega-c|k|$ and $\omega+c|k|$, with wave vector k measured relative to the common spatial carrier. A common end means
$$
 \omega=b+c|k|\quad\text{or}\quad\omega=b-c|k|.
$$
That is precisely the dispersion of a scalar free wave after removing an arbitrary carrier and choosing one frequency branch. The measurement leaves both b and the sign unresolved.

## What one receiver would do

Prepare two copies. Compare them with a filter that asks how much of one returns to the prepared mode of the other. Use a different time delay t on each launch, and set the spatial separation to ct. Spatially separated receivers, or a programmable optical simulator, can sample the surface without a material object travelling at light speed. Keep all misses.

For [three isotropic shells](jitterwave.md) with wave numbers 1,2,3, weights 1/6, 2/6, 3/6 and speed one, draw $t/\pi$ with density $12u^2(1-u)$ between zero and one.

| Temporal frequencies | Regular readings every $\pi/4$ | Predicted mean match on the randomized scan |
|---|---|---|
| 1, 2, 3 | Reference | 5.066% |
| 1, 2, 11 | Identical to reference | 3.377% |

At each regular reading, the extra eight radians per unit time complete a whole number of turns. No increase in the number of copies at those times can distinguish the two. Varying the delay exposes the difference. The [proposed 12,000-launch comparison](jitterwave-trials.csv) allows for loss and bias. It can reject this particular alternative with high power under the calibration assumptions. It cannot establish exact linearity against all alternatives. These numbers are predictions and simulations.

## What became simpler

| Question | Geometric result | Conventional comparison and remaining input |
|---|---|---|
| Can distances supply a common clock? | [Three clocks](sharedtime.md) can agree in every pair test but fail around a triangle. [One reference](onehistory.md) spanning every mode does suffice for continuous pure probes under exact stationary matches. | A common Hamiltonian gives stationarity immediately. Inferring it needs additional conditions. |
| Can space support a continuum of wavelengths? | [Bounded frequencies in a stationary pure match](bandtime.md) allow commuting translation generators. [Rotational symmetry at every delay](roundwave.md) then gives the required angular averaging after centering. | The ordinary Fourier representation starts with translation generators. The inverse proof assumes pure projector geometry and ideal data. |
| What does a minimum in time select? | [Shortest wait](fastlight.md) for a target state change selects this same wave law if every beat respects a calibrated speed cap. [Rare violations](beatmass.md) can spoil an rms inference. | The distance is the angle between states. A ray of light taking a shorter route through spacetime would be a separate claim. |
| How much needs to be measured? | [One surface average](fronttrace.md) works at long times. [Ten ideal delays](shelltimes.md) suffice for three known shells. [Continuous variation](jitterwave.md) gives a finite resolution bound. | A conventional wave equation yields the dispersion by substitution. The inverse question asks if another spectrum could produce the extremum. |

For the three-shell forward calculation, both descriptions use the same three wave numbers, two independent weights, one speed and a calibrated filter. There are two relative temporal frequencies before imposing a straight line. The ideal extremum fixes those up to one common sign. A single averaged match tests the specified relation. The model still needs isotropy in three dimensions, a coherent translation overlap, radial calibration and the observed extremum or a physical principle implying it. A conventional plane-wave calculation is shorter when the equation of motion is already given.

## How far this goes toward a geometric explanation

This is a **boundary reconstruction** in a limited sense. Given information about the preparation, one can infer an occupied dispersion law from a property on a surface. No reconstruction of an arbitrary interior state or gravitational holographic dual has been shown.

The two routes agree conditionally on a scalar wave law. Neither establishes why nature selects the extremum, the speed c, the sign of time evolution, or an action unit. Multiplying the entire classical pulse by two preserves all normalized matches while quadrupling its action. An individual detector record and its energy still require a physical account. Standard waves and quantum overlaps predict the same comparisons given the stipulated readout.

**Next decisive question.** Does a local response with a finite signal front already force the boundary maximum? Compare a massless wave with a massive one at the same front speed. If both obey the proposed locality condition and only one attains the maximum, identify the extra assumption explicitly. Screen finite-propagation theorems first.

[Protocols, programs, plots and data for Notes 70D–70L](README.md#research-record) · [End-to-end assessment](../RESEARCH_PLAN.md#what-a-complete-explanation-still-owes-us)
