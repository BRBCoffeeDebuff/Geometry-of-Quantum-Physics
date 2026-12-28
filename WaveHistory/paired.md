# 27O · Can two ordinary pulses tell us how the meter sees one quantum?

[Research record](README.md) · [Prior work](paired-protocol.md) · [Proof](paired-proof.md) · [Simulated test](paired-test.md) · [Next question](../RESEARCH_PLAN.md)

**Sometimes they can tell us enough, even though they leave more than one answer.** Send a weak pulse. On the next launch try the same pulse with its wave turned upside down. Record the signed response against a reference wave, including every failed attempt. Neither preparation is a single photon.

![Two calibration curves, different predictions from agreeing meters, and how a ten percent loss erases a useful guarantee](paired.png)

## Why those two?

Think of two arrows in the space of prepared states. Point them almost the same way. Most of each arrow represents the empty mode. Take their difference on paper. The shared part cancels and the difference points almost exactly toward the state with one excitation. This is a statement about **state vectors**. Combining opposite electric fields at a beam splitter can simply give a dark port.

The two measured distributions tell us how much the meter separates the pulses. Where one pulse often gives a particular reading and the other rarely does, the formal difference must give that reading some weight. The fact that all probabilities add to one limits what is left to assign elsewhere. The [geometry](paired-proof.md) gives the entire range of possible histograms of the absolute reading under a common quantum measurement.

## A worked comparison

Use the [four-direction score](four.md). On each trial measure one signed component. A reading with magnitude 1.5 vacuum RMS units scores one, a reading of zero scores zero and very large ones also score zero. The usual ideal quantum prediction for one excitation is **0.76436**. Now set aside the usual formula for how the meter reads that state. Keep only the two calibrated pulses, their known overlaps with the target, and the rule that the same quantum measurement is used throughout.

* With ideal calibration probabilities in fine bins the possible mean lies between **0.75246 and 0.77659**, rounded outwards. Two different meters fit the very same probe histograms and approach opposite ends.
* With two million simulated calibrations the one-sided 99% lower bound is **0.74354**. That clears the 0.71862 comparison for linear classical projections with the stated reading and angle errors.
* At 95% meter efficiency the simulated guarantee falls to **0.70210**. The usual quantum mean still clears the comparison. These two calibrations alone no longer guarantee it at the chosen strength.

## Why this leaves something to explain

A classical noisy wave can produce the **same calibration data**. It can give a different answer when presented with something labeled “one excitation.” The lower bound comes from a common quantum probability rule connecting those three preparations. A meter with a side channel identifying the source can also fool this test. To confront the classical model, measure the target on separate blinded launches.

We have removed the explicit quadrature formula for the target from this prediction. We have kept the state geometry, the identity of the target and a common measurement assigning probabilities by squared amplitudes. Ordinary quantum mechanics gives the answer more directly when we trust its precise model of the detector. The extra calculation tells us what can survive uncertainty about that model. It does not explain where one quantum of action comes from or which outcome becomes a record.
