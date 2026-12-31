# 40F · Why a push that adds one can require much more than one

[What the meter does](paircost.md) · [Literature and protocol](reserve-protocol.md) · [Proof](reserve-proof.md) · [Checks and test](reserve-check.md)

**A meter that changes the wave needs a source of action. The average change can hide how much that source must have ready.**

Draw a wave as an arrow. Give it a fixed push to the right. If it points right, it gets longer. If it points left, it can get shorter. Squared length measures action here. A long arrow can gain a lot of action from the same small push. Averaging over directions hides that effect. The controller has to cover a gain **when it happens**, even if the next wave loses just as much.

For a single oscillator quantum optics gives a similar picture with discrete counts. Take a push that adds one quantum on average. The source secretly chooses a number from zero through sixteen for each launch. The apparatus must work for every choice with a fresh independent supply. It need only reproduce the output photon counts.

![Minimum starting action of the controller and its required tail probabilities](reserve.png)

|Required agreement on each input|Least mean stock before the push|Smallest possible hard limit on starting stock|
|---|---:|---:|
|Exact|3.279347 quanta|No finite limit|
|Within 0.05 in total variation|2.790361 quanta|9 quanta|

The second rule allows a probability error of at most five percentage points on **every set** of counts. On a sixteen-photon launch the reference produces 25 or more photons about 7.91% of the time. A supply that never holds nine cannot do that even within the tolerance. An empty input gives the strictest requirement for having **one** quantum available. Preparing only the brightest input misses some of the cost.

## A short rule

For each possible extra amount, find the input that most often needs at least that much. The controller must have that much available at least that often. One common distribution meets all the limits together. The [proof](reserve-proof.md) explains why, even if the starting supply itself is in a quantum superposition.

As the biggest possible input grows, the least average stock grows like its square root. The ideal mean change still stays at one. **No fixed normalizable supply works on every number input**, even with a tolerance below half. A finite set of inputs is different. Vacuum and one photon alone allow exact count histograms with mean initial stock about 1.368 for this push.

## What this rules out

This is a generous model of a controller. It can use free memory, change the incident state and lose phase information. Ready stock, net work and energy stored in a detector record are three different costs. Preserving optical interference is a harder task. The [preceding pulse experiment](paircost.md) uses only two preparations and assumes powered control. This test does not invalidate its calculations.

The arrow gives a useful explanation for the growing range. Ordinary wave geometry already gives that part. The discrete quantum calculation assumes the very action ladder we want to explain. We have learned something about the cost of using that ladder, while its physical origin remains open.
