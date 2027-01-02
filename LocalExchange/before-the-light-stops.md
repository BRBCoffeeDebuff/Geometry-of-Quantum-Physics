# What entered before the light stopped?

[One pulse](../ONE_PULSE.md) · [Previous guide](one-dark-window.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine turning off a light pulse after 40% of its energy has arrived. How much has the detector already taken? Repeat the experiment, this time letting the entire pulse arrive. Could the final energy be the same fixed amount every time a counter fires, and zero otherwise?

That question connects the geometry of a wave in time to the energy in one record. We found a useful obstruction and a physical counterexample. Both depend on what the meter actually reports.

## A one-line test

Use one unit of light energy. Suppose the incident pulse has the same profile on every launch. The receiver starts empty, cannot draw power from elsewhere and counts every bit of energy that it has irreversibly captured. Stopping the pulse leaves the earlier part alone.

* If the full pulse eventually deposits 0.8, at most 0.4 could already have entered by the early stop.
* If it eventually deposits 0.1, at most 0.1 could already have entered.

So **cap each final reading at 0.4 and take the average. The earlier mean cannot exceed it.** The actual instruments need only see one stopping point per launch. Choose which part to suppress independently of the source and receiver.

![The gap between energy already absorbed and the most a binary final record permits, with the widest allowable histograms](beforetheend.png)

A simple saturating model absorbs an average of $1-e^{-s}$ after receiving energy $s$. The early mean is 0.32968 and the final mean is 0.63212. If the final reading were always zero or one, clipping would give only 0.25285. The early mean would exceed that by **0.07683**. The [full proof and test design](beforetheend.md) also give the largest possible variance when all the early means are specified.

## Why a photon can give the two means

In ordinary quantum optics put one photon in two separated parts of a pulse with early and late weights 40% and 60%. Choose the absorption probabilities for the early and late modes independently, about 82.42% and 50.41%. The early contribution to the absorption probability is then $0.4\times0.8242$. Add the late contribution $0.6\times0.5041$ to obtain the final probability. The predicted energy is a full photon or zero.

Those two efficiencies are chosen to match the two means. With equal efficiencies the contrast disappears. The quantum input has 40% of its energy in the early part **on average**. The classical inequality assumes a corresponding upper bound on each trial. A classical source that randomly delivers all its energy early or all late can also reproduce this test. Establishing how much the pulse shape varies from trial to trial is the next experimental problem.

This is a proposed comparison with one restricted classical mechanism. We have no experimental result and no prediction that contradicts quantum mechanics.

## What kind of receiver can imitate the counts?

The [previous guide](one-dark-window.md) used a counter with ten separate time windows. We can remove that complicated electronics from the model. Let a thin absorbing layer fill quickly and empty into a slowly cooling thermometer. Once it fills, more intensity mostly passes through. A dark interval now matters more than extra brightness elsewhere. [One heat threshold](hotlayer.md) suffices for every list of possible count answers in the previous four-route example. It takes specially prepared waveforms, high sensitivity and a long cooling time. The construction still fits the probabilities from outside.

A temperature threshold fixes how much heat the thermometer shows when it trips. Light can also pass through, remain in the layer or escape to the bath. Those accounts must be measured separately. If the trip energy is fixed, doubling the light frequency halves its corresponding action $E/\omega$. No common quantum of action follows.

## When geometry helps

The three-phase comparison asks whether an average of two silent signals is still silent. In physical terms this means the detector's silent fields form a convex region. The answer depends on its dynamics and its readout.

| Receiver and readout | Result | Physical limit |
|---|---|---|
| [Linear absorption with cooling](hotlayer.md) | Convex silence follows from positive weighted energy sums. | A single saturating layer can overturn it. |
| [Instantaneous saturation in equal slots](heatcurve.md) | The sharp nontrivial threshold is half the largest heat one slot can supply. | Requires a physical lower limit on the independently variable time intervals. |
| [Finite recovery with all captured energy measured](resetcuts.md) | Convexity holds through two-thirds of the layer capacity. Separated flashes give failures above 78.69%. | The interval between those bounds remains unresolved. Include late releases. |
| [One or many recovering sites](sameheating.md) | Fractional and all-or-none sites can have identical mean histories for sufficiently energetic flashes. | Individual calorimetry can separate them. A full site would overdraw a weak pulse. |

## Does a common past matter?

Yes. A detector tuned to make the broadest possible distribution at one known pulse length cannot generally attain the broadest distribution at a second length when the choice comes later. The [two-stop calculation](unannounced.md) gives a way to reconcile the individual predictions. Keep some of the earlier light in another store, then move it to the primary store later. The example needs room for at least 30.68% of the primary capacity. Matching every intermediate stopping point needs 50.68% and a discontinuous primary report. Count the second store too and the seeming late jump has a visible payment history.

This model can work from past inputs. A reconstruction using future boundary conditions would have to reproduce the same energy ledger. Likewise, a description on a boundary must retain enough information to distinguish present light, stored energy and released heat. Distances between wave histories alone have yet to determine these material variables.

**End-to-end assessment.** The clipping test and common-history criterion are simple geometric consequences of energy balance. They explain which records a class of receivers can produce. The ordinary quantum calculation of the two absorption probabilities is shorter and supplies the full-or-zero prediction once a single photon is assumed. Deriving the source, the action scale and the individual record remains open.
