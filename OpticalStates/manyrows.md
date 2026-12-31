# 42H · The lamp that hides its triples

[Proof](manyrows-proof.md) · [Test and controls](manyrows-check.md) · [Search and design](manyrows-protocol.md) · [Index](README.md)

Two lamps flash independently on demand. One sends either nothing or two photons. The other sends either one or three. If you count every photon you can tell them apart immediately. But what if you put the light through a ringing chamber first?

![Even and odd lamps have the same average. Matched filters lose the triple.](manyrows.png)

Both lamps average 1½ photons per flash. Count all unordered pairs within each flash and the averages match again. A flash of three contains three pairs, so three pairs on one quarter of the odd lamp's flashes average to the same as one pair on three quarters of the even lamp's flashes. We also arrange for the wave shapes of these smaller samples to match.

You might expect the occasional triple to settle the question. A single chamber can completely miss it. Contributions to its wave amplitude can cancel for **every** pitch, decay rate and stop time. In the example the full probabilities of finding zero, one, two or three inside are identical for both lamps, even with perfect precision. This differs from [a pair](randtime.md), which cannot stay hidden from every continuously varied setting.

## What changes the answer?

Split the light into three paths. Make the third chamber listen to a different pitch from the other two. A triple now has a chance of getting through. Simpler still, put a broadband counter on each path directly. With the chosen inefficiencies and false counts, the predicted chance of all three firing on a trigger is about **0.021% versus 1.529%**. No observations were made. The [table](manyrows-clicks.csv) retains all eight possible records.

## What does a clock buy?

Imagine six photons instead of three. To guarantee that some setting lets the whole group through, five different chamber settings suffice if everyone must stop at once. With three independently chosen stop times, three settings suffice. They are used in pairs. Fewer settings always leave some possible wave invisible in this experiment.

These are minima for this family of filters, with one fully addressed input channel, variable settings on many identical preparations and exact zero versus positive response. Tiny probabilities can be effectively invisible. The argument says nothing about light choosing a shortest route. It says which records contain enough joint information to tell us how much arrived, **assuming** the photon model.
