# 37W · The price of recovering a full quarter turn in real time

[Research path](chain.md) · [What was already known](deadline-protocol.md) · [Proof](deadline-proof.md) · [Checks and experiment](deadline-check.md)

**Two pulses can reveal a timing limit.** Prepare a waveform that starts after noon. Separately prepare its broadband quarter turn. The rotated waveform has a tail that extends **before** noon. A recorder can see that tail, even though it must be silent on the first waveform until noon. Neither pulse is created by shifting a signal backward in time. They are different inputs, prepared in advance.

Suppose a receiver turns a waveform into channels whose total squared signal is exactly the waveform's action. It tries to represent phase by rotating those channels at each instant, with no amplification. How closely can its two outputs agree after rotation?

* The first record is zero before noon. Everything the second record contains before noon is unavailable for agreement.
* If the agreement reaches 99% of the ideal signed area, **at most 1.99% of the second record's action** can be in that early part. This is the right-triangle rule, $1-0.99^2$.
* For a specified test pulse the full two-component description computed after both records are available assigns 10.33% to the early part. That is a valid way to analyze stored data. It would be misleading as an account of when a live receiver already had the data.

![A bound at the time cut and a separate example of a sequence that postpones the output](deadline.png)

## Why this matters for the proposed geometry

The real minimum over a history [can be accumulated causally](cut.md). Representing the full phase by a simultaneous rotation places a much stronger demand on that same receiver. On arbitrary real waveforms, as the rotation approaches perfection, the fraction recorded by **any fixed deadline** goes to zero for every fixed input. The proof uses the fact that rotated future waveforms can approximate any earlier trace, though doing this can require a great deal of action.

There are actual mathematical designs approaching this limit. Chain together more and more of the fading memories at each rate. The total action remains exactly right. For a pulse with two opposite lobes, the basic design has tallied half by the end of the first lobe. With 1,024 stages it has tallied just 1.96%, while recovering 99.22% of the phase.

An apparatus built only for one known repeating tone can use a quarter-period delay. The theorem needs the much larger signal class. A general detector could also keep other information or use a different rule for a record. The conventional complex waveform is the simpler calculation. What we have learned is why treating its two components as immediately available records can fail. The limit does not require a second direction in spacetime, give a universal action unit or explain the choice of one detector.
