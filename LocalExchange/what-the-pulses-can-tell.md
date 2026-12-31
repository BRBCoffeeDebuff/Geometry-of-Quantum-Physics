# What eight pulses tell us about a hidden record

[Research plan](../RESEARCH_PLAN.md) · [One pulse](../ONE_PULSE.md) · [Index and replay](README.md) · [Earlier guide](what-a-second-reading-writes.md)

**If a wave loses its interference, did something learn which way it went?** A single pulse cannot settle that. A tiny memory can scramble the phase of two pulses and still have no readable information about either route. A longer sequence lets us ask a sharper question. How well could *anyone outside the sequence* know the middle routes?

## Try three, then four

Imagine a rail with two paths for every pulse. With the paths separate, mark which one the pulse takes by a plus or minus. Call that measurement Z. Recombine the paths first and use the two outputs as signs instead, and you have measurement X.

Take three pulses in succession. Measure X on the two ends and Z in the middle. Multiply the three signs. Random phase shifts applied to balanced inputs give plus and minus equally often. Even if the phase shifts agree perfectly, they cannot tell us what the middle route will be.

A reused two-state memory can make the product **always positive**. There is a loophole. A source could prepare the middle route in advance to agree with the other two signs. Now try four pulses and choose either the first or the last triple at random after preparation. Separate pulse states, even with shared randomness, win at most three times in four. The same memory can win every time. [Proof and counterexamples](firstfour.md)

If exactly the same device keeps emitting in a steady state, a perfect triple has an especially simple explanation. Inside any such finite quantum memory there must be two complementary measurements, represented by perpendicular axes on the Bloch sphere. In the real amplitude plane they act as reflections across lines 45 degrees apart. Together the reflections give a quarter-turn. One can leave the rest of the memory out of the visible calculation. [Derivation](onecorrelation.md) · [Extra outlets](outlet.md)

This is one place where geometry simplifies the explanation. The proof assumes quantum linear dynamics. A real quarter-turn in a memory does not derive the complex phase of all matter.

## Try eight without trusting the source design

~~~text
pulse          1   2   3   4   5   6   7   8
route trial            Z   Z   Z   Z
one test trial             X   Z   X
~~~

On a test trial the three measurements can slide together to any of six positions. Choose at random. On a different trial a reader outside all eight pulses tries to give the entire four-sign route answer. It cannot consult the end pulses. Prepare the same kind of train for the two trials, without telling the source which measurement is coming.

Suppose at most **0.15%** of triple products are negative on average. A random guess gets all four routes right 6.25% of the time.

| What could be inferred? | Result within the model |
|---|---|
| [How often can a private reader get all four right?](routeguess.md) | At most **9.236%**, and a particular meter achieves it. |
| [How much information could a private system contain?](routebits.md) | At most **0.0532 bits** out of a possible four. A different meter achieves this bound. |
| [Does it have to contain anything?](routebits.md) | No. An uncontrolled random phase can produce the same pulse statistics for an empty reader. |
| [Does a given amount of information require one particular energy?](meterenergy.md) | No. With the same information and pulse state the mean stored energy can change by a factor of **3.56** even for fixed level spacings. |

For the last row, picture interchanging the labels of several drawers. The files are equally readable. If the drawers sit at different heights, however, raising a file costs different amounts of energy. The levels are supplied by a physical meter. This observation gives no reason to choose their spacing.

![Frequency of a correct four-route answer and the risk of rare complete copies](routeguess.png)

The two ceilings answer different questions. Making the train longer drives down the probability of a lucky complete guess. It still permits a reader that copies the entire train on occasional trials. Checking one random triple measures an average. It will miss most such trials.

## Where the geometry helps

A phase reversal of a middle pulse flips exactly two of the triple signs, two places apart. Separate the signs into odd and even positions. Each list must have an even number of flips. Counting changes on two lines gives both information limits. It replaces a search over the internal workings of every conceivable quantum reader.

There are two other ways to expose shared memory. [Exchange two entire trains](trainpurity.md) to bound how much coherence can be hidden inside a closed memory. [Exchange two pulses of one train](oddlevels.md) to test the multiplicities of the memory's energies under a specific conservation law. These different experiments can be confused if one sees only the word “exchange.”

## What to try in the laboratory

The simplest separation uses four pulses and trusted path combiners. The [four-pulse protocol](firstfour-protocol.md) controls the choice between overlapping triples. The stronger [eight-pulse test](outlet.md#experimental-and-numerical-checks) requires very low loss, calibrated phase and independent blocks. Missing products count as failures. A ceiling on the outside information does not tell us whether a private detector actually read or stored it. A separate [meter measurement](meterenergy.md) tests the energy assignments.

All numbers here are calculations or simulations. Ordinary quantum theory gives the same predictions. The geometry of changes helps with counting and the memory axes help with the physical picture. We still assume binary waves, quantum probabilities, access restrictions, a preparation and calibrated measurements. The meter calculation adds a Hamiltonian and a drive. It has no advantage in independent physical assumptions over the conventional derivation.

The [shortest-path investigation](../TemporalPaths/minimum.md) still needs both alternatives until recombination. The [boundary description](what-one-delay-fixes.md) still lacks a physical conversion from phase to an action unit. Neither a hidden time direction for light nor a physical holographic storage mechanism follows from these pulse tests. The next question is what happens to the energy source if it too must be included in the dynamics.
