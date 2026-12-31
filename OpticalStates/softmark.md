# 53A · How small calibration errors can send a whole wave astray

[Proof](softmark-proof.md) · [Checks](softmark-check.md) · [Literature and protocol](softmark-protocol.md)

Split 128 paths into two groups of 64. A calibrated reader reports the right exit on about 96.9% of single-path trials. Now send an equal, in-phase wave through the first group. The same reader can report the **second** group every time. All of this is possible with the usual single wave, at the exact minimum surface cost.

The faulty reader reverses just one special combination of the paths. Each individual path has only a small part in that combination. When 64 waves add coherently the reversed part can change everything.

![A stability bound for fixed size and a coherent detector that defeats a size-independent one](softmark.png)

There is a positive result for the source. When the budget is close to one and phase-independent path calibration is reliable, most of the wave must rotate like the ordinary wave or its conjugate. The bound covers infinitely many possible extra rotation patterns. It also controls the reported probabilities for a **fixed** array size as the errors vanish. It is conservative. At three paths the bound on the change in any path event is about 1.96 percentage points when both input tolerances are $10^{-8}$.

This still allows an arbitrarily small shift in every exact order. It also shows why we need to distinguish identifying the wave from trusting the reader on a superposition.
