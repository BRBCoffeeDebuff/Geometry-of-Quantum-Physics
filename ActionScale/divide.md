# 33R · Can two simple tests explain the shape of the probability curve?

Imagine preparing two weak waves and asking how alike their states are. Add the same wave to both. Does the answer stay the same? Now compare a wave to silence. Send two independent pulses, each with half its power. Is the chance of passing **both** silence tests the original chance?

If both rules hold exactly, the probability falls as the exponential of a squared distance. We can derive the shape without specifying how a beam splitter acts on arbitrary quantum states. We still assume quantum transition probabilities and a continuous response near silence.

The trick is to make many smaller copies of a difference on paper. The probabilities turn into ordinary squared distances in a large space. Dividing the power twice halves the amplitude. That operation makes a halfway wave exactly halfway between the endpoints in this space. Repeating it rules out bending any straight line. See the [proof](divide-proof.md) and [prior Gaussian characterizations](divide-protocol.md).

![Common offsets can distinguish windings, and small errors can conceal a wrong weak-signal scale](divide.png)

## One experiment and one trap

In dimensionless oscillator units take the pair $(0,1)$. Compare it with $(i,1+i)$. Conventional coherent states predict the same result $e^{-1}=.367879$ for each. A hidden third harmonic carrying a quarter of the squared length gives .135335 for the second. Both obey the exact silence test. A ninth harmonic evades this specific check. The [independent number basis calculation](divide-cutoff.csv) converges to the distance calculation within $10^{-8}$. The two models use ordinary quantum states. A classical instrument calibrated to report an exponential of measured squared wave separation could imitate the means. The experiment addresses a preparation law.

Use two independently prepared pure systems per comparison, a calibrated swap measurement and a signed result $+1$ or $-1$. Its mean is the squared overlap since swapping the product exchanges its two factors. Randomize setting order, retain every trial, and preassign a zero score to an unreadable result. Independently bound total bias per mean by .005, including missed results, source impurity, phase error and swap visibility. Verify identical and orthogonal reference pairs and the commanded complex amplitudes. Without this budget the decision is inconclusive.

The [single primary contrast](divide-test.csv) uses 4,245 independent pairs per setting. Reject the common-offset equality for an absolute difference above .116272079. The choice is half the .232544158 predicted gap. Each sample mean has tolerance .053136 beyond its bias. The union Hoeffding bound $4e^{-n(.053136)^2/2}$ is below .01 for either specified model to fall on the wrong side. A null result excludes this resolved third-harmonic alternative at the designed power. The other harmonics are held-out calculations, with no extra decisions.

The right plot shows a different trap. An arbitrarily weak component can oscillate very rapidly as the preparation knob moves. At $K=1024$ the division error is below .000008 everywhere, yet the response to tiny differences is twice what a unit-sized comparison suggests. Precision on absolute probabilities alone leaves the very weak response uncertain.

## What this buys

The usual derivation starts with coherent states and reads off their overlaps. Here two probability symmetries replace the exact Gaussian formula. They leave the same labels, an unknown quadratic calibration and the same observable. The geometrical gain is an explanation of straight lines. It gives no new photon law. The [counterexample with an excited reference](divide-proof.md#3-remove-one-premise) motivates testing the role of the lowest energy next.

[Code and cumulative record](README.md) · [Phase from time advancement](rigid.md)
