# 33S · A clock can replace the power-division rule for one tone

Draw a dot on a sheet. Its distance from the center is the amplitude of a tone. Its angle tells you where the tone is in its cycle. Now draw a second dot. Suppose sliding the two dots together across the page leaves their measured similarity unchanged.

What does a clock add? Let the center stand for the only lowest-energy state, and let the clock turn each dot once per cycle. Compare a fixed dot to another going around a circle. Express their dissimilarity as minus the logarithm of the probability of matching. **Over a full turn the average dissimilarity must equal the sum of their separate dissimilarities from the center**, at least close to the center.

That is exactly what ordinary squared lengths do. Think of a rotating arrow added to a fixed arrow. The cross term in their squared length averages to zero. The surprise is that this property forces a continuous circularly symmetric cost to be a squared length. [The proof](ground-proof.md) also recovers which way the complex phase turns.

The reason energy matters is that the overlap as a function of angle has harmonics going in only one direction. A unique lowest state fixes its constant term. Near the center that term is large enough for the logarithm to keep this simple averaging property. We need no rule about a beam splitter.

![The effect of allowing a second kind of motionless record](ground.png)

## A way to break it

Let one extra coordinate keep a record of amplitude even though it never moves with the clock. The [explicit quantum model](ground-proof.md#4-a-counterexample-with-extra-ground-states) has many lowest-energy states. It preserves the sliding test and the direction of time. At amplitude .4 its similarity to silence is .76656. At amplitude .8 it gives .48672. A single ground and the other hypotheses would give $.76656^4$, about .34529. In the plot the conventional curve uses the .4 comparison to display the same starting calibration. The experiment uses no fitted parameter.

## What an instrument could decide

For two independently prepared pure systems a signed swap measurement has mean squared overlap. Use the reference and a pulse at .8 for one swap. In a second arm use four independent reference–pulse pairs at .4, multiplying the four signs for a single score. Independence makes its mean the fourth power. Repeat with 13,005 independent blocks, 65,025 swaps in total. Randomize order and record every attempt, with a missing result scored zero.

Independently calibrate amplitude ratio, source purity, reference reset, missed outcomes, swap visibility and inter-pair correlations. In particular a common drifting reference can break the product rule. Require total systematic uncertainty at most .005 **per block mean**, with the four-swap allowance shared across its inputs. If that cannot be demonstrated, report the test as inconclusive. Reject the equality on an absolute difference above .07071038. The [design](ground-test.csv) uses $4\exp[-13005(.03035518)^2/2]<.01$ by the two bounded-mean tail bounds. This also limits missed detection under the specified .141421 alternative. The [.6 and 1.2 checks](ground-data.csv) are descriptive.

Equality cannot certify uniqueness. A significant failure challenges the joint calibration, common-offset, ground and pure clock premises. Both examples already live in conventional quantum mechanics. A classical meter measuring squared amplitude differences and applying an exponential response could return the same means as the conventional coherent model. No raw classical detector law or new fundamental effect is inferred.

## Balance sheet

The conventional calculation inserts $\langle z|w\rangle=\exp(-|z|^2/2-|w|^2/2+\bar z w)$ in calibrated units. This investigation recovers that expression from properties of the clock and probability geometry. It trades [equal division](divide.md) for a unique ground, on one plane with two real coordinates and one unknown scale. The latter can sometimes be checked spectroscopically. We still assume pure rays, their probability rule and an advancing clock. No universal action unit or detector event follows. A translating pulse has a different orbit.

[Prior work and protocol](ground-protocol.md) · [Proof](ground-proof.md) · [Record](README.md)
