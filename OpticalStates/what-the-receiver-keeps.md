# Does a fixed receipt mean a whole packet travelled?

[Research plan](../RESEARCH_PLAN.md) · [Follow one pulse](../ONE_PULSE.md) · [Earlier guide](when-two-readings-work.md) · [Reproduction](#reproduction)

**No. A field counter and a receiver's final energy meter can give different answers in a perfectly reversible quantum device.** This is a useful limit on our geometric explanation. It does not solve the problem of why a detector produces a single permanent result.

## The experiment to picture

Give a sender an unknown qubit, a state that can point in any direction on a sphere. A receiver must get that state back intact, even when it is entangled with something left in another laboratory. Beforehand, the two stations may share an energy reserve. Require them to return it in exactly the same joint state so the experiment can run again.

Take the energy of one field excitation as the unit. In one proposed apparatus a fresh supply loses three quarters of that unit every time. The receiver banks exactly three quarters. The only travelling field has whole excitations. The reserve makes up the local difference, and the amplitudes recombine to restore it.

![The incoming counter and the final meter ask different questions](smallerstep.png)

| On independent launches | Predicted reading for the same source |
|---|---|
| Replace the receiver by a field counter | Empty 25% of the time, one excitation 75% |
| Leave the field intact and read the final energy store | Three quarters on every use |
| Test the delivered qubit and original joint reserve together | Pass with certainty in the ideal implementation |
| Randomly reverse the sign of the occupied field before decoding | Joint return passes on 62.5% with the specified reader and failure flag |

This is a [calculation and proposal](smallerstep-check.md). The two energy readings belong to different experimental arrangements. There is no assertion about the path of an individual unmeasured photon. The example uses a 14-component entangled reserve, 16 one-photon modes and quarter-step storage. It is a counterexample to a claim of necessity. It would be an expensive way to send a qubit.

## The simple result underneath

Look at the lowest energy the receiver's half of the reserve can occupy. At that energy, the incoming field must be empty. Suppose the original reserve takes up three independent directions there. If the receiver kept no energy at all on a branch, it would have to fit the restored reserve and the new qubit into the original three directions. It needs six. A reversible operation cannot do that.

[That counting argument](repaid-proof.md) survives arbitrary finite internal degeneracies. With a common energy ladder and only one step to spend it forces a one-step receipt. [Allow finer storage](smallerstep-proof.md) and the same argument rules out zero but no longer forces the field's first step. If the reserve has a finite number of levels and the receipt is fixed, its fractional part must cycle through the available energy remainders. A quarter-step difference needs at least four positions. No rule here picks the spacing of the laboratory's ladder.

## What changed as we removed assumptions

| Question | Finding | What the comparison costs |
|---|---|---|
| [Does erasing a bit pay for a click?](blankprice.md) | Equal control lengths allow different payments. | A blank memory and an energy supply have different jobs. |
| [Must light carry a whole photon?](solelight.md) | A sharp source and exact recovery exclude vacuum in the stated model. | A classical yes or no is a weaker task than a qubit. |
| [Can the mean hide empty readings?](quietqubit.md) | Yes. At a mean of one the [eight-level maximum](vacuumcap.md) is 43.75% empty. | A coherent source and an unrestricted receiver are required. |
| [Can the mean fall below one?](silentletter.md) | For a qubit the minimum with unrestricted coherent reading is 0.75. | Several internal states at one source energy and access to a phase reference. |
| [Can a real independent clock do that perfectly?](clockreader.md) | Exact recovery still requires the message to survive removal of all coherence between photon numbers. | An independent clock can improve approximate recovery. |
| [What about a shared clock?](commonstore.md) | With one shared energy step a qubit can cost 0.6 on average. | The stations may consume prearranged correlations. |
| [Can the reserve be used again?](repaid.md) | Yes. A steady receipt can coexist with fluctuating field numbers. | The complete joint state must be restored. Local tests can miss a phase error. |

The two appearances of 0.75 have different meanings. One is a minimum mean in a model with unrestricted reading. The other is a feasible fixed payment in a device with a returned reserve. Optimality of the second is unresolved.

## Where the end-to-end explanation stands

* **Time and distance.** The [minimum over a surface bounded by a wave history](clock.md) gives a useful way to compare light pulses. The relevant distance concerns possible histories. Interference retains both alternatives. A [rule keeping only the locally shortest offer](../TemporalPaths/minimum.md) loses phase information. A measured arrival time requires a clock model.
* **Holography.** A surface can record a field and its relative phase, subject to a reference. The [boundary program](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) also asks which internal resources are reconstructible. The present examples make the incoming field, the receiver's prior share and their correlations separate ingredients. Boundary data for one subsystem do not specify the whole apparatus. No gravitational duality or extra time dimension follows.
* **Quantum predictions.** The shortest conventional calculation here is to put the sender and reader into separate energy sectors and require inner products to be preserved. That is also our proof. The geometric picture explains why the lowest sector matters. It has not reduced the physical assumptions of quantum mechanics. Probabilities, allowed spectra, composable quantum registers and coherent operations were supplied.
* **A real event.** A perfectly transmitted state is not yet a permanent record. The amount retained by all receiver systems need not be the amount in one named detector. We still need a rule for individual outcomes, a scale for action, and a model covering joint and missed detections. No departure from standard quantum mechanics has been established.

## Reproduction

From the repository root with the [pinned environment](README.md#replay), run

~~~sh
python3 -B OpticalStates/verify_receipts.py
~~~

The [verifier](verify_receipts.py) regenerated 23 tables and nine plots for Notes 54F–54N byte for byte in a disposable copy. The source immediately before these studies was `e9ba0ab09a66a8c5efbf6b618c8614396c98780c`. The final construction is in `c86b880`. Each note links its prior-work screen, assumptions, proof, checks and data. The experiments are proposals, with separate error budgets. The code tests idealized models.

Next, test whether a simpler shared resource can pay two thirds of a field step. That is the first unresolved denominator above the half-step lower limit for the qubit. An independent priority is to identify which physical premise would select a spectrum at all. Improving a communication bound alone cannot establish an explanation of quantum physics.
