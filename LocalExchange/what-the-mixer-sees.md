# Can three directions explain one quantum?

[Research record](README.md) · [Programs and replay](README.md#replay) · [Previous guide](what-a-contact-fixes.md) · [Research plan](../RESEARCH_PLAN.md)

**Three directions can check whether two meters use the same scale. The same test works on a wave whose energy varies continuously.** This separates an explanation of agreement between instruments from an explanation of why an individual detector receives one quantum.

## Predict first, mix second

Imagine two light inputs and a pair of meters. Before anyone touches the mixer, write down a prediction for the **sum** of the two final readings. Then let someone else choose the setting at random. Repeat with many different inputs drawn from a specified distribution.

Suppose both meters give a reading equal to the intensity. Moving light from one output to the other leaves the sum unchanged. Now suppose each meter squares the intensity. A split of two units into one and one gives a total reading of two. Sending both units together gives four. A well-chosen mixer exposes that curvature.

The [forecast test](forecast.md) puts a number on this idea. Even a predictor with detailed knowledge of the preparation has to contend with uncertainty about the future choice. Its average squared error bounds how far the two instruments can be from **one common slope**, including noise in their individual readings. This is a statement about a late, independent laboratory choice. It needs no signal coming back from the future.

## Which directions?

In a two-mode experiment each output compares the two inputs with a particular relative weight and phase. A point on a sphere records that comparison. Its latitude tells you the relative weights. Its longitude tells you the phase. The other output is opposite it.

- A balanced splitter and a phase dial give points on the equator.
- A splitter transmitting about **21.13%** with phases 0°, 120° and 240° gives three perpendicular directions. They measure the three axes equally well.

![Two transmission choices give the same optimum, and the balanced phase scan misses an axis](prism.png)

Here is the practical difference. Define calibration error by comparing each meter separately with its best straight-line response, requiring a common slope and allowing separate zero adjustments. Average over the specified input and add the two mean squared errors. If the mean squared error of the sum forecast is 0.01 in squared meter units, the best three directions guarantee total calibration error at most 0.03. The balanced three-phase scan only guarantees 0.04. These are population statements. [60L](prism.md) gives a finite-data example.

For more modes, make the overlap between any direction in one setting and every direction in another equally strong. In three modes, [four choices](bases.md) suffice. A wave going to a single output in one arrangement spreads evenly across all three when analyzed in another.

## Does this explain discreteness?

The very same bounds follow from two different starting points. Conventional quantum optics supplies a ladder of occupations, and thermal light has a geometric distribution over its rungs. Classical random waves with independent Gaussian quadratures supply a continuous exponential distribution of intensity. The ordinary wave calculation and the number calculation give exactly the same correlation rule when each uses its own normalized polynomial readings. It is a power of the squared overlap. That is why [both choose the same mixer](continuous.md).

![The normalized quadratic response produces identical error curves with discrete and continuous inputs](continuous.png)

A constant meter always passes. Checking a nonzero slope needs an independent reference, and checking a common action across colors needs more than changing a splitter. Even perfect calibration says nothing about why one mark is permanent.

## What can tell the accounts apart?

Add an earlier optical reference and keep every pulse. A pair source and a classical mixture can give **identical signal light**. In our numerical example, about 11.14% of pulses register in exactly one of two signal banks in either case. When we require an earlier reference flash **as part of the counted joint event**, the fractions of all pump pulses are 8.53% for paired numbers and 1.71% for the correlated wave mixture.

The [full calculation](idler.md) uses an established photon anticorrelation test. Its assumptions include two calibrated independent banks. Electronics that suppress simultaneous hits can fake the effect. The mixer can be removed without changing this comparison. A mixture of perfectly paired number labels also passes, so this test alone cannot demonstrate entanglement. No detections were made in this project.

## What got simpler, and what remains assumed?

| Step | Short conventional account | What the geometry buys | Main input still needed |
|---|---|---|---|
| [Resonance](carrier.md) | Two local clock labels change by opposite amounts. | One active three-dimensional space describes all common controls. | A separate conserved meter need not equal the clock generator times a universal action. |
| [One pitch](cross.md) | Conservation equates the price of each allowed exchange. | One preloaded input can connect two previously unrelated transitions. | Conservation also on that extra input and evidence for the link. |
| [Finite ladders](scramble.md) | Average over redistributions with fixed sum. | One weighted path gives the optimal coefficient for any matched ladder size. | Two specified finite ladders and a uniform preparation. |
| [Many-mode mixing](bases.md) | Propagate every occupied input through the optical network. | Two overlap matrices of size $m$ handle all degrees of nonlinearity for $m$ modes. | Matched thermal preparations, passive transformations, local stationary meters, an independent late choice and no memory channel. |
| [One mark](idler.md) | Compute the joint probabilities of three binary records. | No geometric improvement on the standard counting calculation. | A source model, a detector model and a record correlated with the preparation. |

The time-space idea still has a precise use. A [distance to the space of early wave changes](reach.md) limits what can be received. The new sphere describes how *modes* are compared. Neither construction establishes an extra spacetime direction or literal travel by a shorter route. A holographic description restricted to the signal state would have the same boundary data in both preparations. It would need access to correlations with the reference to explain their joint readings.

**Next question.** The paired source and the mixture with the same paired occupations differ in their relative phases. [60P in the plan](../RESEARCH_PLAN.md) asks which additional comparison can see that difference without an absolute phase shared by the two laboratories. The overall program still owes an explanation of the unit of action, a specific individual outcome and its lasting record.
