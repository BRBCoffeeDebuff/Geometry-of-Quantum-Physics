# Where does the phase go?

[One pulse](../ONE_PULSE.md) · [What is left when the signal disappears?](when-the-output-is-blank.md) · [Research plan](../RESEARCH_PLAN.md) · [Evidence and replay](README.md#replay)

Put a splitter in front of two lights. One lights up 70% of the time and the other 30%. Can a second device, hidden inside the splitter, keep a perfect record of which light will flash?

**The counts alone leave both answers possible.** To learn more, vary the phase between an empty launch and a launch carrying one excitation. Compare how much of that phase reaches each output. If both outputs keep nearly all the phase they can, very little information about the route can have escaped. This is a prediction about a reversible device before the lights are read.

## Draw three arrows

Picture the state of the hidden device as an arrow. Draw one arrow for an empty launch, one for the left route and one for the right. An arrow close to the empty arrow is hard to distinguish from it. If both route arrows stay close to the empty arrow, they also stay close to one another.

Take squared overlaps of .98 with the empty arrow on each side. Each route arrow can turn through about eight degrees. Even turning in opposite directions leaves an overlap of at least
$$
 \cos(2\arccos\sqrt{.98})=.96.
$$
The usual quantum calculation gives the best possible outside guess at most
$$
 (1+\sqrt{1-4(.70)(.30)(.96)^2})/2=73.7622\%\ \text{to four decimal places}.
$$
Always guessing the more likely port already gets 70%. The extra information could improve accuracy by at most 3.77 percentage points. The same limit holds if the arrows need extra coordinates to describe unresolved modes. [Proof for mixed records, unequal weights and more ports](routecopy.md) · [Known two-state and equal-weight results](routecopy-protocol.md)

![The phase comparison constrains a hidden observer. Reusing an uncontrolled sign can defeat the test.](routecopy.png)

## What would we actually measure?

1. Calibrate the route probabilities on excited inputs. On other launches prepare equal waves of empty and excited input with a randomly chosen plus or minus sign. This needs a physical phase reference.
2. At one port mix two independent outgoing signals on a balanced splitter. Subtract the two photon numbers. Reverse that difference if the input signs differed. Include all the empty trials. Repeat at the other port. For fields with at most one photon per input the two averages .343 and .147 give the example above. [How this measures phase recovery](signswap.md)
3. In a programmable version make the hidden device accessible to a separate reader. Make it register a guess before the light is read. Compare its success with the bound, including calibration and statistical errors. A reader exceeding the bound challenges the preparation, isolation or readout assumptions. [Trial records](routecopy-trials.csv) · [Precision needed](routecopy-power.csv)

**Try to fool the instrument.** Apply a random sign to each route and reuse the same signs on both launches. The two signals still agree. A register capable of controlling those signs coherently can store a perfectly readable route on an individual launch. In simulation the reader always succeeded. With 100,000 records per setting the inferred ceiling including errors was just 84.11%. The failed prediction exposes a shared memory. The next experiment should compare each signal with a reference that never enters the splitter.

## Why counts sometimes look sufficient

Try three two-state sites. Use two orthogonal input signals equally often. Suppose the sites light up on 25%, 15% and 10% of trials. The sum, one half, is special if these sites carry the whole quantum state.

There is just one way for every site to be empty. Two orthogonal signals cannot both fit in that direction. At least half the average weight must lie elsewhere. Every other configuration costs at least one occupied site. At exactly half, configurations with two occupied sites are too expensive. With a suitable choice of input basis the device therefore sends one basis state to the empty configuration and the other to a wave spread over the three single occupations. Its squared amplitudes are .50, .30 and .20.

Test the first site's ability to return half of an entangled pair. Calibrate the best local phase correction. The return probability is $(1+\sqrt{.50})^2/4$, about **72.86%**. Let an unobserved fourth system copy the output pattern. Every count stays the same and the best return drops to **37.5%**. [Proof and circuit tests](manyexits.md)

![With only the three sites the counts impose a lower bound. The copied pattern violates the three-site assumption.](manyexits.png)

## What failed reversals tell us

A failed reversal has at least two possible causes.

* The information is present but the chosen operation fails to retrieve it. [Two identical writes](threeblanks.md) store the whole signal yet give different results when run backwards with a fresh replacement. With one example of a mixed replacement, the joint probability of acceptance and recovery ranges from 55.61% to 91.5%.
* The accessible memory actually lacks part of the information. With a [pure initial receiver](oneexit.md), one output direction seen 62.5% of the time guarantees at least 56.25% optimal pair return in the example. An initially mixed switch achieves the same output frequency and only 43.75% optimal return.

## How far does the geometry reach?

| Question | What the picture explains | What it needs |
|---|---|---|
| Can a route record be hidden? | Two small turns limit how far apart the two records can get. | One common empty state, independent phase tests and exclusive routing. |
| Can we locate a shared wave? | A two-dimensional signal space cannot fit inside one empty direction. | A reversible write and a complete inventory of the physical sites. |
| Is this simpler? | For two routes one angle calculation replaces modeling the hidden device. For many routes one real optimization suffices. | Ordinary quantum state space, the probability rule and a calibrated apparatus. |

The [distance between histories](../TemporalPaths/minimum.md) and the angles here concern possible wave states. Minimizing a distance by selecting a single path too early destroys observable interference. Nothing here establishes an extra physical time direction. For [holography](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) the useful question is how much the boundary readings force about the interior. A bound on a hidden record falls short of reconstructing the interior or deriving gravity.

These are conditional proofs and simulated instrument tests. They leave open why an individual irreversible event occurs, why an excitation has a universal unit of action and how matter and spacetime arise. No difference from conventional quantum mechanics has been established.
