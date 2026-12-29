# 35O · Three ways to turn down two lights

[Sources and comparison](paths-protocol.md) · [Minimality proof and scope](paths-proof.md) · [Numerical study](paths-data.csv)

Imagine two detectors. You know the entire distribution of energy reaching each and even the entire distribution of the sum. Can a correlation still hide?

**Yes.** [Six changes to a probability table](../ActionScale/ports.md) can leave all three distributions intact. The new question is whether the changes would show up on the way to the final settings, as we turn the controls. There are models that preserve every required speed, noise and mean check on those three paths.

The choice of the third path matters. Use the first two to turn down each beam separately. On the third turn them down **at different rates**. For each path, also compare the effect of phase delays with the same relative rates. This uses the two directions in the [time drawing](../RayGeometry/route.md). One moves along time and the other smooths the signal.

## How three paths can suffice

1. Check the first output while the second is left alone. Under the [brightness bounds](ramp.md) its readings must have Poisson statistics.
2. Repeat for the second. We now know both readings are whole numbers in the proposed units. We still do not know the joint probabilities.
3. Let the second control run $\sqrt2$ times as fast. The combined comparison fixes the distribution of the first reading plus $\sqrt2$ times the second. Each pair of whole numbers has a different sum. This pins down every joint probability.

For $d$ outputs, $d+1$ such paths suffice. Fewer cannot suffice under these particular assumptions and arbitrary real-valued readings. If we already have [whole-number readings](local.md) and the weighted mean calibration, a single separating path suffices. Each path is a continuum of comparisons. This is a count of types of control, not a count of shots.

![Two alternative joint laws differ from independent readings only at some combinations of rates. Even a separating rate has closely spaced lines at high energies.](paths.png)

## A test with ordinary ratios

Imagine a coherent source with mean two and a 70/30 splitter. Compare its ordinary joint distribution with the six-bin change. On every launch add the first reading to $\sqrt2$ times the second. Count scores between .85 and 1.15. The probability falls from **18.947% to 16.947%**. Using 1.5 in place of $\sqrt2$ works equally well for this example. Simply counting how often the first side has one and the second has zero is even easier if both are resolved.

The [specified comparison](paths-test.csv) uses 35,978 independent attempts, .002 total probability bias and a 1% directional risk bound. The single window distinguishes the examples. It cannot recover all possible hidden correlations.

A differently altered table passes the 1.5 test for its **entire** weighted histogram. A finite list of rational settings always leaves a mathematical way to hide some changes at large enough readings. Real instruments have finite resolution. Near coincidences matter even for a nominally irrational ratio. The [proof](paths-proof.md) gives the separation and cutoff costs.

## What this contributes

The projection idea is established mathematics. Combining it with the time ruler reduces the required family of ideal preparations from an independently adjustable box to a few paths. We also know how to extend a misleading probability table along the tested paths themselves.

Ordinary quantum optics makes a shorter prediction for a known coherent source. A passive splitter and a vacuum input give two independent coherent outputs. Our result asks the converse question about **energy probabilities only**. It does not prove the state is a product, that the detector has no hidden work source or that an individual event is inevitable.
