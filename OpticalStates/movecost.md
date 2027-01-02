# 57D · How far must a pulse move the recording?

[Proof](movecost-proof.md) · [Checks](movecost-check.md) · [Literature and protocol](movecost-protocol.md)

Imagine two stacks of records, one for a blank source and one for a pulse. Pair up the records to make the **average squared change** as small as possible. Call that minimum $B$. Measure every change relative to the noise in the unused port of the splitter. This distance between distributions is the squared Wasserstein distance.

Let the splitter transmit a fraction $t$ of the intensity. Its unused input adds independent Gaussian noise. A reader of the retained wave may have access to any number of coordinates, know the phase, and make its own random decisions. For the probability $x$ of a flash on blank and $y$ on pulse, we get a simple rule

$$
 \boxed{y\le 5x+\frac{t B}{10(1-t)}.}
$$

The five is a convenient choice of test. It is not a new constant of physics.

At one eighth transmission with 1% false flashes, the usual surface displacement for a two-unit pulse has $B=8$. The rule gives at most **16.43%**, close to the best possible general ceiling of **16.42%**. Ordinary coherent counting at 80% efficiency gives **18.95%**. To imitate the latter the initial distribution would have to move by at least 9.76 squared units, counting every informative coordinate.

![A single displacement and a mixture of displacements lie under the same linear bound. A weight near five separates the proposed model from ordinary counting.](movecost.png)

We have traded one assumption for another. We no longer have to count modes, randomize the phase or assume the input blank has a particular distribution. We **do** need a bound on the change of the whole recording. In a programmable analogue, running both preparations with the same noise samples gives one possible pairing and hence an upper bound. Knowing only the energy of the visible wave would miss signals written elsewhere.

This is a lower limit on the information that would have to accompany the light in a classical account. It does not tell us where the light traveled or how much a material detector absorbed.
