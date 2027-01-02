# How much action can a flash borrow?

[Research plan](../RESEARCH_PLAN.md) · [Previous guide](what-the-meter-sees.md) · [Research record](README.md#research-record)

Imagine that we can measure exactly how much light flows into a detector. We see two flashes on a clock. Could the light itself have supplied a fixed amount for each one?

Give the meter a little store, like a capacitor. It holds at most **1.25 units** and may start full. A steady pulse brings **two units in a microsecond**. We charge one unit for each flash. The numbers make this a testable illustration. Where the unit would come from is still open.

## First allow the meter time to work

Flash at 100 ns and again at 300 ns. If the two payments are instantaneous, only .60 unit has arrived by the second flash. The initial store must supply 1.40 units by then and must also have room for what arrives later. Keeping every bit of the incoming light with no other use requires capacity 1.60.

Now allow each transfer to spread anywhere within 120 ns of its mark. By 420 ns, .84 unit has arrived. Even a completely closed device can manage with a store of **1.16**. The left panel shows how. A mark on a clock alone cannot tell us which calculation applies.

![One possible transfer schedule and the minimum storage for different pairs of marks](paymentwindow.png)

[77S proves the exact capacity rule](paymentwindow.md) for ordered, overlapping windows and a varying ceiling on the payment rate. Its proposed gap test narrowly missed the power target. The decision is preserved.

## Then allow surplus light to escape

The meter can now discard unused action. A long pause between flashes no longer forces the store to overflow. But a shortage still matters. Compare two pairs 230 ns apart.

| Marks | When the payments can happen | New action available | Can the meter pay? |
|---|---|---|---|
| 10 and 240 ns | −110 to 360 ns | .72 | No. Even a full store leaves .03 missing. |
| 400 and 630 ns | 280 to 750 ns | .94 | Yes. The store can cover the balance. |

![Pairs arriving early, late or close together and what happens if the allowed times are widened](spillpair.png)

[77T gives the three clock comparisons](spillpair.md). In this example, the two flashes cannot both be paid for if the second precedes 255 ns, the first follows 745 ns, or the gap is under 135 ns. For two ideal photons in a single flat pulse, each time is an independent uniform draw before sorting. The colored part occupies **28.0575%** of the triangle. After accounting conservatively for resolution, jitter, missed photons and other faults, the proposed test still expects at least **9.245%** of scheduled launches there under its specified quantum comparison.

## What the geometry buys us

A two-dimensional picture of **recorded times** now tests a claim about what happened between them. The same picture works for a literal fluid tank. Its assumptions are ordinary conservation, bounded storage and the physical identification of a payment with a mark. Neither phase geometry nor a boundary representation has supplied this last rule.

Ordinary powered electronics can imitate the timing statistics without drawing one calibrated unit from the light at each flash. A bursty source might also supply action just when it is needed, even if it appears flat on average. We need independent measurements of the wave and the energy supply before interpreting a failure. There are no experimental results here.

[Earlier instantaneous model](../WaveHistory/wheel.md) · [What an external supply changes](../ActionScale/credit.md) · [End-to-end questions](../ONE_PULSE.md)
