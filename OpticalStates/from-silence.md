# How much of a quantum state can a surface reveal?

[Plan and current assignment](../RESEARCH_PLAN.md) · [One pulse through the apparatus](../ONE_PULSE.md) · [Research record and replay](README.md#replay)

A detector has one bit to offer. Either all monitored outputs are quiet or something responds. Give the experimenter a reference wave of one fixed brightness. They can change its shape, phase and division between paths. **For at least two paths a sufficiently dim reference can separate every pure optical state from every other quantum state.** The statement requires the whole surface of ideal probabilities. No one launch contains that information.

Try the simplest example. Send a single excitation down one of two paths at random. At reference strength two, the chance of complete silence is exactly the same as for a blank input, for every phase and every way of dividing the reference. Turn the reference down to one and the chance with the excitation is half that for blank. The brighter reference has erased a distinction in this experiment.

![The guarantee for a blank ends at strength two. Matching a pure target with a mixture may require excess total weight.](dimsphere.png)

## Two places where geometry enters

**The history of light.** Put a time record of the integrated field on a circle and fill it with the surface of least integrated squared slope. In the [wave calculation](route.md) the cost is energy divided by angular frequency, summed over frequencies. The cost of filling a difference of two records gives a squared distance. After fixing an action scale, the exponential of minus this cost gives an ideal coherent-wave match probability under the [calibration assumptions](square-and-record.md). This is a minimum over descriptions of a time signal. Changing the phase on a longer path can still change a detector reading. A light ray choosing the fastest arrival would discard that information.

**The set of probes.** Fix the total squared amplitude $t$ in those units. The possible complex references in $d$ modes lie on a sphere with $2d-1$ real coordinates. This boundary describes which tests the laboratory can perform. A pure optical state supplies a complex amplitude whose magnitude determines each quiet probability. The way magnitude and phase fit together across directions constrains the missing radial information. This is the sense of boundary reconstruction used here. Neither surface identifies a physical extra time dimension, gives a gravitational dual, or establishes a shorter flight time.

## What the tests changed

| Step | Question | Outcome |
|---|---|---|
| [46A](keepwave.md) | Does a repeatable lamp tell us what light survived? | No. Two devices light on 63.2% of the same inputs. A second test of the original wave gives joint rates of 39.96% and 22.68%. |
| [46B](emptyrow.md) | Are sensible probabilities for every individual reference sufficient? | No. One such table predicts a probability of $-2/9$ after two copies meet. |
| [46C](oneabsent.md) | Can an absent event force a pure-state form? | For one smooth mode, yes, given independent preparations and the optical rules below. A small rate alone is insufficient. |
| [46D](oddtaps.md) | Can the smoothness premise be tested? | Selected signs of array probabilities imply it in an unbounded sequence of tests. The events rapidly become impractical. |
| [46E](jointscan.md) | Can different paths choose their phase conventions separately? | Reversing one phase while leaving the mixer fixed can demand a negative probability. A mixed set of tap directions recovers one joint pure amplitude under the comparison rules. |
| [46F](oneshell.md) | Is one brightness enough for pure states? | Yes with all phases and at least two modes. A single circle fails. Some signs need exponentially many trials even with feedback. |
| [46G](dimsphere.md) | Can a mixture agree with a pure state on the surface? | At $0<t<d$ no positive normalized alternative can do so. At $t=d$ even the blank has a competitor. Other mixtures can still agree with one another. |
| [46H](eightphases.md) | What does an experimenter actually need for one known excitation shape? | A random common phase can suffice. Eight exact settings bound the target population from below by 99.9787% when all readings agree with the ideal. Every finite list leaves an ambiguity. |

## Where the premises enter

There are two different arguments here. They should not be joined into a circular explanation.

1. **Inferring a form.** Take two independent copies of an unknown preparation. Add and subtract corresponding paths. Draw a weak sample of the differences. A quiet main output with a tap response has no term proportional to the sampled power for identical pure inputs in quantum theory, by exchange symmetry. In reverse, the [joint argument](jointscan-proof.md) uses the measured absence of that term, consistency of joint probabilities, a calibrated Gaussian blank, inverse mixing, integration over ignored settings and regularity. It recovers a single complex amplitude for the scan. It does not derive the null for every source.
2. **Recognizing a state.** For the [dim-sphere result](dimsphere-proof.md), grant the full quantum positivity and normalization rule for the competitors. Splitting the reference among modes with all phases accessible makes it possible to compare their weights one excitation level at a time. A rival matching a pure scan can push this surface weight toward higher levels. On a dim sphere higher levels cost more probability. Normalization prevents the shift. This is a test within a quantum model. A mechanism producing positive quantum states still has work to do.

Conventional optics gives the quiet probability in one line, $\langle z|\rho|z\rangle$. For a known single excitation the simplest explanation is an ordinary phase average of this projector. The geometric account clarifies what can be discarded and which directions need testing. It uses the same $d$ complex coordinates, Gaussian normalization, mode calibration and probability observable. For a general pure input it still takes infinitely many coefficients without a cutoff. No net reduction in fundamental assumptions has been shown.

## What could be measured

| Design | Preparation and record | Scope |
|---|---|---|
| [96 launches](oneshell-check.md) | Blank versus a known one-excitation input. Move the reference to an unused path. | Cheap contrast for two specified sources. |
| [501 launches](dimsphere-check.md) | Blank versus any input with zero blank population. Randomize the two-path reference. | This comparison allows arbitrarily many excitations. |
| [6,993 launches](eightphases-check.md) | One excitation in a known wave versus population at most half. Randomly use one of eight phases. | Applies at the effective measurement plane. |
| [8,500 pairs](jointscan-check.md) | Stable and independently randomized pair phases with identical input count distributions. | Tests a phase and independence assumption with two copies. |

Each row is a separate design at one-sided .01 error per direction under its own calibration envelopes. No family-wide error claim or observed trial data. All predictions are compatible with ordinary quantum mechanics.

## Return to the physical question

The strongest missing link is the step from **which state was present** to **where its action went on this launch**. Next compare two devices with identical accessible optical outputs and different divisions of absorbed energy between the meter, its controls and an unobserved exit. Start with the [energy-meter test](steps.md), [pointer cost](payment.md) and [remaining wave](remains.md). Specify the extra measurement needed to exclude each alternative. A pulse certificate cannot close that account by itself.

[Reproduce 45 tables and eight figures](README.md#replay) from Notes 46A–46H. Their individual protocols link the pinned sources, search logs and predeclared comparisons. These are conditional proofs, counterexamples and simulations. No priority or experimental discovery is asserted.
