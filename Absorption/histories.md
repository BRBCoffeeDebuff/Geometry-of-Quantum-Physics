# 30R · A shortest history still needs a rule for choosing one

[Research record](README.md) · [Prior work and frozen comparison](histories-protocol.md) · [Proof](histories-proof.md)

Take twelve launches. Each lamp gets half a unit each time and can store one. Each launch one lamp spends a whole unit. Suppose the apparatus can consider the entire past and future, picking a history that moves as little energy between the lamps as possible.

**Three wins in a row are impossible at either lamp.** The most it could have is one saved unit and three incoming halves. That makes two and a half. Three full payments would require help. Yet a zero-transfer history is possible, for example by alternating. Even an apparatus choosing its own initial fill cannot choose a three-win run and still minimize transfer.

![Up and down paths for a finite reserve. With one unit stored, at most half a bit per gate is possible at zero traffic. The bound rises to one when enough energy is available for transfers.](histories.png)

For independent fair arrivals, twelve launches allow 4,096 sequences. Only [190](histories-counts.csv) can minimize traffic here. Checking for triples alone misses some failures. For example **A A B A A** contains no triple, yet A must pay four units with at most three and a half available.

## What if nature chooses randomly among the shortest histories?

* Alternate forever after a single toss. Each lamp wins half the time. Once the first win is known, all the others are fixed.
* Start both stores half full. Toss a fresh coin every two launches. Use its result to pick AB or BA. Each pair returns the stores to their starting levels. The average unpredictability is half a bit per launch.
* Give every distinct minimizing string of a chosen length equal probability. That is another fair law by exchanging A and B. It allows a different set of beginnings from a fixed half-full start.

All three prescriptions minimize the same cost. The [maximum possible entropy](histories-proof.md) in the long run is exactly half a bit per launch with one unit of storage and zero flow. That statement counts the surprise in the **order**, even though each separate result may be perfectly fair. The rate rises if the budget allows traffic. At a sixth of a unit per launch the full bit is possible again, agreeing with [30Q](balance.md).

## A short memory test

Keep both detector flags in each fixed gate. Put the raw first-lamp bits into nonoverlapping groups of three. Count 000 and 111. Independent fair destinations give one such group in four, on average. The ideal minimum rule with one-unit stores gives none. The [instrument calculation](histories-proof.md#triples-with-readout-error) includes false and missed reports. It tests a strict payment condition on every gate. Neither a power meter averaged over many launches nor a purely electronic mark establishes that condition.

**Decision.** Minimizing traffic across a history can give strong predictions, and here they disagree with the ordinary independent one-photon prediction. Supplying equal weights on the shortest histories cannot repair the missing sequences. If any power supply is allowed to pay for the flags, the restriction on the order disappears. The cost we minimized was the amount of energy moved between lamps. A physical distance in a time geometry would be a separate hypothesis.
