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

**Try to fool the instrument.** Apply a random sign to each route and reuse the same signs on both launches. The two signals still agree. A register capable of controlling those signs coherently can store a perfectly readable route on an individual launch. In simulation the reader always succeeded. With 100,000 records per setting the inferred ceiling including errors was just 84.11%. The failed prediction exposes a shared memory. A way around this is to supply a separate reference path. [Follow the wave through the single-launch test](#can-one-launch-do-the-job).

## Why counts sometimes look sufficient

Try three two-state sites. Use two orthogonal input signals equally often. Suppose the sites light up on 25%, 15% and 10% of trials. The sum, one half, is special if these sites carry the whole quantum state.

There is just one way for every site to be empty. Two orthogonal signals cannot both fit in that direction. At least half the average weight must lie elsewhere. Every other configuration costs at least one occupied site. At exactly half, configurations with two occupied sites are too expensive. With a suitable choice of input basis the device therefore sends one basis state to the empty configuration and the other to a wave spread over the three single occupations. Its squared amplitudes are .50, .30 and .20.

Test the first site's ability to return half of an entangled pair. Calibrate the best local phase correction. The return probability is $(1+\sqrt{.50})^2/4$, about **72.86%**. Let an unobserved fourth system copy the output pattern. Every count stays the same and the best return drops to **37.5%**. [Proof and circuit tests](manyexits.md)

![With only the three sites the counts impose a lower bound. The copied pattern violates the three-site assumption.](manyexits.png)

## What failed reversals tell us

A failed reversal has at least two possible causes.

* The information is present but the chosen operation fails to retrieve it. [Two identical writes](threeblanks.md) store the whole signal yet give different results when run backwards with a fresh replacement. With one example of a mixed replacement, the joint probability of acceptance and recovery ranges from 55.61% to 91.5%.
* The accessible memory actually lacks part of the information. With a [pure initial receiver](oneexit.md), one output direction seen 62.5% of the time guarantees at least 56.25% optimal pair return in the example. An initially mixed switch achieves the same output frequency and only 43.75% optimal return.

## Can one launch do the job?

Yes, if we have a spare optical path. Send part of the wave around the device. Call that path the bypass. Delay the choice of measurement until the incoming wave is ready. Randomly do one of three things on each launch.

| Setting | What to record |
|---|---|
| Direct | Look at the bypass and both signal exits separately. Keep every pattern, including silence and simultaneous flashes. |
| First comparison | Mix the bypass with the first exit at a splitter adjusted to make one output dark when the waves match. Record any flash there. |
| Second comparison | Do the same for the second exit. |

Write R for the wave in the bypass and x for the wave at the selected exit. A splitter can subtract a known multiple k of R from x. For one photon, an ideal detector on that difference output flashes with probability
$$
 \frac{\|x-kR\|^2}{1+k^2}.
$$
Here the waves can include extra components for the polarization, pulse shape and records left outside the instrument. We have made a **squared distance** measurable. A wave that leaves a distinctive trace outside cannot cancel completely against a reference that lacks that trace.

If the device knows the choice early it can save a perfect copy during direct measurements and leave no trace during comparisons. This control failed the test as intended. With late choices the [one-launch proof](darkreference.md) tolerates a wandering reference. Even a slow drift between launches need not spoil the inference. For the 70/30 example we can tune the splitters to recover the same 73.76% ceiling.

**What if the lamps cannot count photons?** Credit only a correct prediction of a sole signal flash. Count every flash at the bypass or at the tested difference output against the prediction, even in a coincidence. The [threshold calculation](manyclicks.md) works at arbitrary brightness under calibrated independent loss. Treating every flash as just one photon fails in a five-photon example.

## Can the readings themselves establish a single excitation?

Two questions that are weak separately are strong together.

* **Was there any light at a difference output?** If neither comparison ever lights it, the incoming wave has to point in one direction in the space of paths. A bright pulse can do this too.
* **Did two direct detectors ever fire together?** A pulse confined to just one path can avoid coincidences regardless of brightness. But two photons in the required shared wave have a positive probability of splitting up and lighting two lamps.

Under the optical assumptions, exact zero error in both tests allows only an empty input or one photon in the specified shared path. Real experiments see finitely many launches. A correlated pair can hide more effectively than two independent photons in the intended wave. We therefore calculated the smallest error over **all** pairs. Every additional photon can only increase the chance of a click or coincidence relative to the corresponding two-photon sample.

![The least possible error at each photon number, and an example of what finite data can tell us about the one-photon part.](onebright.png)

In a simulation with 80% efficient detectors, 500,000 launches and the stated calibration allowance, the lower confidence limit was **64.49%** for one photon in the required path. The actual simulated weight was 70%. Even a fluctuating mixture of ordinary coherent waves with Poisson counting can put at most **36.79%** of its weight there. For a mean of u photons the chance of exactly one is $u\exp(-u)$, largest at $u=1$. The coherent control passed its own prediction. [Proof and data](onebright.md) · [Exact check of the constant](onebright-exact.csv) · [Simulated records](onebright-trials.csv)

This is a way of testing a source using known optics. We assume the counting law, admission of all relevant paths and the behavior of the splitters. A hidden mode can evade both tests. No energy was measured, and an on/off flash alone cannot establish what action the detector gained.

## How far does the geometry reach?

| Question | What the picture explains | What it needs |
|---|---|---|
| Can a route record be hidden? | Two small turns limit how far apart the two records can get. | One common empty state, independent phase tests and exclusive routing. |
| Can we locate a shared wave? | A two-dimensional signal space cannot fit inside one empty direction. | A reversible write and a complete inventory of the physical sites. |
| How many excitations can fit? | Darkness confines the path. Two registered paths test extra occupancy. | Full mode coverage, a calibrated detector law and an optical model with photon sectors. |
| Is this simpler? | For two routes one angle calculation replaces modeling the hidden device. For many routes one real optimization suffices. | Ordinary quantum state space, the probability rule and a calibrated apparatus. |

The [distance between histories](../TemporalPaths/minimum.md) and the angles here concern possible wave states. Minimizing a distance by selecting a single path too early destroys observable interference. Nothing here establishes an extra physical time direction. For [holography](../RESEARCH_PLAN.md#holography-as-a-core-geometric-question) the useful question is how much the boundary readings force about the interior. A bound on a hidden record falls short of reconstructing the interior or deriving gravity.

These are conditional proofs and simulated instrument tests. They leave open why an individual irreversible event occurs, why an excitation has a universal unit of action and how matter and spacetime arise. No difference from conventional quantum mechanics has been established.
