# Why measure phase to check a transfer?

[One pulse from source to detector](../ONE_PULSE.md) · [Previous guide](two-lines-on-a-sphere.md) · [Evidence and replay](README.md#replay) · [Research plan](../RESEARCH_PLAN.md)

Suppose you want a device to give a second wave exactly the amount that arrived in the first. The apparatus has a light that comes on when the received action passes a line. Action here is energy divided by angular frequency, for waves of the same frequency.

Try the device at a succession of brighter settings. It passes every time. **Could it leave the first wave completely untouched between two tests?** Yes. Even a simple fixed coupling can make an extra turn between settings.

![The exchange can pass every regularly spaced test and fail completely between tests.](edgetests.png)

The [exact theorem](edgetests.md) needs true amounts at specially chosen preparations and a restricted type of device. With finite precision, any fixed list can be fooled by sufficiently fast changes. A [triangle of three launches](threehigh.md) gives a useful local check when the wave states rotate together like points on a rigid sphere. It still needs help to cover all the brightnesses in between.

## A second path reveals a missing prediction

Run the same device in two coherent paths. Change the relative phase between the two incoming modes slightly from one path to the other. Recombine the paths after the interaction. Compare the fringe position against a reference at the entrance.

If ordinary Hamiltonian mechanics applies to these wave coordinates, this phase slope answers a different question. Increase both output amplitudes by the same small factor. **How must the input split change to keep that output shape?** [Both measurements give the same number](twoderivatives.md) when the change of input fraction is expressed per fractional change in total action.

This is easy to miss on a drawing of a single sphere. Two devices can move every point on it in exactly the same way, but one can turn both outgoing waves through a shared extra phase. The other path lets us see that turn. In a worked example the predicted signed contrast changes from zero to 0.453 even though the separate intensity readings agree exactly.

## How far that takes us

For a rigid rotation at each brightness we can make the two input preparations a quarter-turn apart on the sphere. Repeat in [fresh random orientations](wrappedprobes.md). Most pairs catch a fast change even if a few phase readings have gone all the way round and landed back on zero. There are real calibration costs. A finite digital list alone loses this guarantee if the device can turn arbitrarily fast.

For one simple fixed interaction, the rotation arrow grows or tilts along a straight line as the brightness changes. [Testing both ends](endpowers.md) now gives a bound in between. Under the specified assumptions, passing the worked design limits the worst error to **2.36% of total action**. These are calculations and simulations for a proposed experiment.

![The fixed interaction stays close to perfect transfer. A sequence of different interactions can miss all the action in the middle.](endpowers.png)

The orange curve is the most useful warning. A device that changes its coupling during the pulse can pass both tests **exactly**, including zero measured rate of change at each end. At the middle brightness it can transfer nothing from a wave launched entirely in the first mode.

## Where this leaves the bigger question

* **What the geometry explains.** A single rule for paired phase and action coordinates relates a fringe measurement to a transfer response. A straight segment gives a check over a continuum of inputs. The same calculations follow from conventional Hamiltonian optics.
* **What remains assumed.** We specified the interaction, the two modes, coherent paths, calibration and the scale on the meter. The result determines how well a device can exchange any supplied amount. Doubling the amplitudes still gives four times the available action.
* **What a complete account would have to add.** Why a source provides a particular action, why one detector retains a discrete record and why the probabilities apply to that record remain separate questions. The [shortest wait for light](fastlight.md) and the [boundary description](fronttrace.md) concern propagation. Neither supplies a discrete source or a detector law.

The next useful comparison is to split a wave coherently between two copies of the device and then recombine it. When does that agree with putting the whole wave through one copy? A classical nonlinear medium and a quantum operation on a single excitation need separate predictions for that experiment.
