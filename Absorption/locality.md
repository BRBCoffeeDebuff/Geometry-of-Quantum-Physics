# 30N · Can each lamp decide from the wave it sees?

[Research record](README.md) · [Prior results and frozen test](locality-protocol.md) · [Proof, controls and statistics](locality-proof.md)

Give each lamp the strength of its local wave. Give the lamps as much shared randomness as they want before choosing how to divide the wave. Let them make their decisions separately. No particle carries a destination, and no lamp sees the other lamps' shares.

**Two lamps can do it perfectly.** Give one a random threshold between zero and one. Give the other the amount left over. A lamp lights when its wave fraction is above its threshold. At a 70/30 split a threshold of .64 lights the first lamp. The other threshold is .36, too high for the second. Every split gives precisely the familiar proportions with one lamp lit, except for zero-probability exact ties.

The same idea fails with three perfect lamps.

## Ask each lamp one question

Pick two of the lamps at random and send half the wave to each. Imagine freezing the random inputs just before making the choice. Each lamp now has one answer to “Would you light on half a wave?” Write the answers at the corners of a triangle.

![Three yes-or-no answers cannot disagree on all three pairs. The highest common efficiency that works on every possible split is two divided by the number of lamps.](locality.png)

Two of the three answers must match. Select those two and both will light or both will stay dark. This triangle argument is [established work](locality-protocol.md). Its application here rests on each lamp really getting the same local pulse whichever partner is chosen.

## How much loss changes the answer

Suppose the target probability for lamp i is its fraction times its own efficiency, and there must be no simultaneous reports. The remaining probability is silence. The exact criterion for a common response law on every split is simple.

**Add the efficiencies. The sum must be at most two.**

If two lamps could say yes to half a wave on the same draw, selecting those two would give a double. Thus at most one lamp can be ready to answer yes to half. Its average across all sites is the sum of the efficiencies divided by two. Conversely, the [construction](locality-proof.md#necessary-and-sufficient-condition) randomly enables at most two sites in advance and gives them complementary thresholds. That suffices for *every* division of the wave, including unequal fractions at many ports.

Four stations of 50% efficiency can imitate the whole record law this way. Four at 75% cannot. This conclusion allows arbitrary correlations between local thresholds. It leaves open how to supply the full energy of one reported event to a lamp that received only a fraction of a wave.

## A test with four lamps

Select one of six pairs uniformly for each launch. Give one point for a single report in the selected pair with the other lamps silent. Give zero for no report. Subtract one for anything else. Keep all launches. Even allowing doubles, the local model averages at most .5.

With 96% one-photon, 3% vacuum and 1% two-photon input, 75% in-window efficiency and .0001 dark probability per recovered detector, standard counting predicts .7233. A particle routed upstream gives the same statistics. A sum of **1,240 or more in 2,048 launches** challenges the specified local response model given a .02 adverse score allowance. [Conditional size below .000565 and power above .99994](locality-cost.csv).

## The strongest counterexample

Delay each half pulse by a tiny amount that identifies its partner when combined with a shared random number. Choose the encoding so that every lamp sees the *same histogram* of delays for each partner. The lamps can nonetheless recover the pairing and reproduce [every one of the conventional four-bit frequencies](locality-records.csv). Even an arbitrarily small shift works if read with arbitrary precision.

A comparison of average pulse shapes alone cannot support the proposed error budget. Without additional control the test stays hypothetical. The triangle concerns information supplied to the lamps. It makes no claim about faster-than-light communication. A global minimum can use the other shares directly. That is precisely the extra information the local model was asked to do without.
