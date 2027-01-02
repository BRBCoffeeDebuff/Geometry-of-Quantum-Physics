# Two rulers can stretch together

[Plan](../RESEARCH_PLAN.md) · [Research record and replay](README.md) · [Previous guide](a-ball-and-a-clock.md)

Imagine that a pulse has two readings. A phase measurement tells you how fast it turns. A balance tells you how much energy it transfers. Energy divided by angular frequency has units of action. Why should different fields ever give the same conversion? And if they agree on every trial, could the common value itself change?

## Try a mixer

A conventional beam splitter rotates two incoming wave amplitudes. Suppose the squares of those amplitudes have been calibrated to energy per angular frequency. Also suppose the two outgoing ports really are separate quantum systems, so measuring one port commutes with measuring the other.

[The calculation](mixscales.md) fits on one line. For a nontrivial rotation the commutator between two outgoing quadratures, one in each port, is proportional to the difference between the incoming quantum scales. It must vanish. This conclusion uses the exact transformation of both wave components and the quantum commutation rule.

**A failure that survives the test.** Before a trial, choose 1 or 1.3 with a fair coin. Make both fields use the chosen value. A mixer works every time. The scales always agree and neither is constant.

## Remove the linear mixer

A device may choose when to transfer. Give each field its own coin instead. A switch that works only when they agree has a chance to act on half the launches. Looking only at the successes hides this difference completely.

![Selective exchange including all unsuccessful launches](twoledgers.png)

[The exchange test](twoledgers.md) assumes each field has its own fixed conversion during a trial. If a transfer preserves both the total time generator and the total energy of the pair, a change in the first field has to be paid for in the second. Subtract the balances. The two conversions must match on successful trials. Monitor work supplied by controls, since an auxiliary pair can pay the difference. A numerical error allowance in the note quantifies this loophole.

In a simulation with a 96% switch on matching inputs, the shared coin gives a 96% overall success probability. Independent coins give 48%. Perfect transfer with independent scales would force a common fixed value. We still need a reason to believe that the scales are independent.

## Can the vacuum reveal the shared coin?

The [Maxwell energy calculation](vacuumzero.md) supplies the separate conversion laws for a specified free-field energy calibration. Then it asks a different question. Watch the energy near a point over a fixed time and progressively shrink the region used to smooth the fields. With a shared fluctuation, a background that grows as resolution improves gets multiplied by the same varying factor. Subtracting its average leaves an increasingly noisy result.

![A common number and a field-dependent background have different predictions for the limiting noise](vacuumzero.png)

For this model, finite limiting variance with one numerical zero per resolution forces a fixed scale. But allowing the subtraction to follow a central field variable gives finite variance even when the scale changes. A single fixed operator rule can do this. A claim that one universal instrument necessarily implements a scalar subtraction would beg the essential question.

The proposed test assumes an instrument that measures the raw smoothed quadratic energy. A photon count does not deliver that number. The twenty-trial calculation in the note is conditional on a measurement model and independent preparations. We have no such measurements.

## What this adds to the whole explanation

| Question | Status |
|---|---|
| Can a wave recording substitute for a spatial average? | [Yes, for free waves and matched weights](a-ball-and-a-clock.md). |
| Can one operation relate the scales of two fields? | Yes, under the specified conservation or rotation assumptions. |
| Does agreement alone fix a constant? | No. Shared drift is a concrete counterexample. |
| Does finite energy noise fix a constant? | Only with an additional condition on the zero of the raw energy in this model. |
| Have we explained a universal amount per click? | No. The work does not choose the action unit, force a discrete energy transfer, select a single outcome or produce an irreversible record. |

The geometry helps separate a change of calibration from a change in a physical signal. Conventional quantum mechanics uses the same oscillator and field calculations here. We have no evidence of a departure from it. The earlier [minimum over time histories and the expanding boundary](light-on-an-expanding-sphere.md) remain conditional results about propagation. They do not resolve the energy zero.

The next question is whether an actual **difference** measured by a local work probe could distinguish the two subtraction rules. Any proposal relying on gravity must specify its source law and what part of the background it measures.
