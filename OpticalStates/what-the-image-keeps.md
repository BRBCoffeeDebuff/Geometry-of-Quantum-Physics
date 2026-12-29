# Which parts of a light pulse can a surface remember?

[Research plan](../RESEARCH_PLAN.md) · [Earlier reconstruction results](shape-and-number.md) · [Study index and reproduction](README.md#replay) · [One pulse end to end](../ONE_PULSE.md)

**A record can be exact and still leave out a physically important comparison.** This is the main result of Notes 42C–42I. It applies to a mathematical surface filled in from the history of a wave and to images made by repeatedly testing a light source. These surfaces represent different information. Neither is established as a physical extra dimension.

## Start with a field changing sign

![A slow and a fast alternation of constant power](localenergy.png)

Read a signed electric field as a function of time. Accumulate that reading. The blue wave traces one tall triangle, the orange wave four small ones. Use each trace as the boundary of a surface and minimize the total squared slope. The minimum is a useful distance squared from silence. It has units of action under a power calibration. The [shortest conventional calculation](../ActionScale/boundary-proof.md) divides the energy at each frequency by its angular frequency and adds.

Can a list of local comparisons recover the surface? In a free quantum current flowing one way, suppose we know the relative entropy to vacuum for every connected interval. That is one number per interval. The [known formula and its consequence](localenergy-proof.md) recover the power at every time up to sets of measure zero. All sign changes in the picture are lost. The two actions differ by a factor of 5.18. Extend this to 64 cycles and the factor exceeds 101. At fixed power and duration there is no positive lower bound in this example without further restrictions.

A **known reference wave** makes the missing sign visible. Interfere with a copy of the slow wave in a balanced mixer. Its difference port receives zero for the slow input and half the total energy for the faster one. This is the smallest [physical comparison](localenergy-check.md) in this group of notes. It is standard interference. It does not require measuring quantum relative entropy. The field examples assume a wide response. A strict frequency cutoff restores uniqueness in exact arithmetic, with a [finite-precision failure](localenergy-proof.md#exact-analytic-recovery-and-its-instability) when pulses can get arbitrarily long.

## Now give the receiver more information

One chamber rings at a selected pitch and decay rate. Choose a time to stop it and measure what was stored. Change the settings for each fresh copy. The resulting image is a function of two rates and one time. What can such a detailed image hide?

![The three disjoint comparisons of four times and the different two-arm records](fourtimes.png)

* **Two photons per launch.** [42G](fourtimes.md) shows that the ideal labeled image of the probability of storing both determines a source described by a mixture of at most two pure pair waves, against every two-photon alternative. Rank here counts independent pair states. It says nothing about how many different frequencies each wave contains.
* **The first failure.** Two orthogonal mixtures of three pure pair waves give the same image and every other single-chamber occupation probability. Draw four clock marks. Comparisons of two pairs of marks that share a time are accessible. The three remaining comparisons use four different times. The [proof](fourtimes-proof.md) explains both why three are necessary and how a determinant makes all three differences disappear from the scan.
* **A way to read the difference.** Split the pulse into two independently tuned chambers. In the [specified test](fourtimes-check.md) both counters fire with probability .004950 versus .000295. These rates include the chosen losses and false counts. They are predictions from conventional quantum optics and require precise joint state preparation.
* **Even the number can hide.** [42H](manyrows.md) gives one lamp that sometimes sends triples and another that never does. All count records of one chamber agree over the whole scan. A direct three-counter test separates them. For an arbitrary $n$-photon wave, $n-1$ different chamber settings at a common variable stop or $\lceil n/2\rceil$ with independent stops suffice to guarantee some nonzero whole-group response. Fewer allow exact cancellation. This is about detecting a group, a weaker question than reconstructing its state.

## Is knowing a response is positive enough?

No. A missed signal and an absent signal can be very hard to distinguish in finite time. For a pair, with calibrated rms duration and angular bandwidth about fixed references, write $L$ for their product. [42C](spread.md) proves a guaranteed rate for one static chamber. [42D](earlychirp.md) gives a wave with an early sweep of pitch and a later fixed note that no tuning handles efficiently. [42E](twopoles.md) adds an independent chamber and a wave with deliberately reversed signs that limits both. The best worst-case rates scale as $L^{-3}$ and $L^{-2}$ respectively for large $L$. A particular input can favor a single chamber.

The rms promises concern unobserved tails. [42F](inside.md) instead uses two measured fractions, one inside a time window and another inside a color band. If $h$ is the best sum for one wave, a pair can evade every uniform positive bound on double storage up to and including $(1+h)/2$. One escaping photon stays in the band while its partner scores highly on both tests. For the example calibration above that threshold, direct broadband counting is much cheaper if we just need to see a pair.

## What would an explanation still owe us?

| Task | Geometry and resources | Conventional comparison | Verdict |
|---|---|---|---|
| Compare two wave histories | One signed function per channel, a clock, power calibration and a rule for the extension | Fourier-weighted energy with the same input | The surface helps visualize why signs matter. It adds no fitted predictive power. |
| Reconstruct the pair state | Three continuous controls and repeated preparations. In the six-dimensional example a general normalized pair density has 35 real coordinates. | Linear quantum measurement of the same density. The repeated-row design misses at least one direction. | Four times explain the rank threshold. Independent settings restore exact determination. |
| See a pair or triple | Two or three calibrated trigger bits, including blanks. Four or eight patterns, with one normalization constraint. | Number-sector weights, passive routing and threshold probabilities | Use the wide detector first if shape is irrelevant. |
| Derive one outcome and its action | A law that fixes source, phase, amount, coupling, stable record and probabilities together | The calculations here assume state preparation, bosonic sectors, the action scale and measurement probabilities. | Still open. No measured deviation, new spacetime path or derivation of a fundamental constant. |

**Next question.** A joint comparison on two *separated* intervals can contain terms missing from the connected-interval formula. Start with the [actual two-interval current kernel](https://arxiv.org/pdf/1809.00026#page=30). Determine which observables are allowed in the gap and test a relative sign reversal against a reference-free joint measurement. A single pair of intervals that already reveals the sign would locate the lost information. It would leave the action scale question intact.

All numerical results here are simulations, controlled mathematical examples or statistical design calculations. The [study log](README.md#42c--can-a-measured-pulse-duration-and-bandwidth-give-a-usable-lower-bound-on-pair-detection) links the source snapshots, prior work, protocols, proofs, raw outputs and controls. No claim of literature priority is made.
