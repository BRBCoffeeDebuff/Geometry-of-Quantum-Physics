# 52T · A one-turn clock can work

[Proof](shortclock-proof.md) · [Checks](shortclock-check.md) · [Literature and protocol](shortclock-protocol.md)

A short clock lacks the time to separate nearby rates. It can still rule out a large population of distant rates if we accept that some will imitate part of the signal. This is an old problem in antenna design. How can the response stay small in **every** unwanted direction?

For the same ±0.1 interval that [needed five turns](clockwindow.md) under a stronger rule, use a single full turn on about 83% of launches. Vary the shorter turns carefully on the rest. This removes the perfect periodic imitations of a fixed dial.

![One-turn responses and the shrinking gap as the clock shortens](shortclock.png)

A tempting alternative is to reverse a fraction of the readings with the common clock held still. That cancels positive responses outside the interval but weakens the center too. With the same 100,000 launches, the first design has about 97% power at the exact center. The reversed version has only 26%. It fails the planned test.

There is another cost. This one-turn prediction needs a smaller error allowance than the five-turn design. A shorter time on each launch need not save total time.
