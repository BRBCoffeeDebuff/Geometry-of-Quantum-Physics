# Can geometry explain why a single path carries one unit?

[Research plan](../RESEARCH_PLAN.md) · [One signal](one-signal.md) · [Previous guide](what-a-turn-pays.md) · [Evidence and replay](README.md#replay)

**A particular geometric rule selects one unit of phase response without putting an input count into the problem.** It also leaves the two winding directions indistinguishable by path measurements. We have a conditional explanation inside a quantum measurement model. We still lack the physical unit of action and the process that produces an individual event.

## The experiment in words

Prepare a marker in the first of three paths. Someone rearranges the paths and turns the phase of each by an unknown amount. A fixed reader must always identify where the marked path went. There is no other message. Next allow the paths to be mixed coherently. Keep the same reader.

What is the least expensive marker that can do the first job? What should its reader report in the second?

The two questions use a proposed definition of expense. Trace out how the **whole wave** changes as one path turns. Fill in that trace as smoothly as possible on an auxiliary surface. A component winding three times costs three. Winding three times backward costs the same. A fraction of a turn can be priced too if the ends of the trace have different phases. Add the costs for the different paths. A single budget must cover every possible setting of the mixer. This last sentence is a physical hypothesis. It mattered more than we expected.

## What changed when we let the zero move

Start with an easier question. The first path has two turns more than any other. Leave their common offset free. An average over mixers gives these results.

![Total boundary cost changes with the number of interchangeable paths](fourpaths.png)

With two paths the cheapest signal is $(1,-1)$. With three, $(1,-1,-1)$ ties with the conventional $(2,0,0)$. With four or more paths only the conventional wave minimizes the average. A source that stays unchanged when we attach a larger mixer cannot obey all these instructions. [Proof and independent propagation](fourpaths.md).

Switch from the average to one budget that covers **every** mixer. Even doing nothing must fit. For three paths, subtracting one from $(2,0,0)$ gives $(1,-1,-1)$ and raises the cost from two to three before any mixing. In fact for any number of paths from three onward the uniform budget selects the usual symmetric wave for a given positive difference. [What a small excess permits](commonbudget.md).

## Can we remove even that supplied difference?

Yes, in the ideal marking task. [The proof](pathmark-proof.md) allows arbitrary mixtures, both winding signs and continuous common offsets. It starts with reversible unitary controls and an ideal quantum measurement. It does not give the source a photon number, a known vacuum or even a nonnegative spectrum. A relative loop closes because opposite turns on two paths can shrink to nothing within the rotation group. This forces differences of orders to be integers.

Two ways to save cost illustrate the main obstacles.

* A shared vacuum contribution can carry part of the signal coherently. A three-path code costs only 2/3. A common half turn drops the success rate to 1/9. It cannot identify every rephased input.
* A wave together with its conjugate can cancel every phase on the marked input. This pair identifies the mark perfectly. It costs one **on average** for three paths. An equal three-way mixer raises the cost to 4/3.

![The two failed competitors and the winding signs that survive](pathmark.png)

The general bound excludes the cheaper hidden alternatives. At the minimum, the only surviving responses are a single forward or reverse turn on the marked path, or combinations of the two. Every other path has zero order. A measurement of all orders would find just one nonzero magnitude.

Now take a wave with output amplitudes $(\sqrt{.7},\sqrt{.3},0)$. Both winding signs give the same path probabilities, 70%, 30%, 0%. The ideal calibration fixes what the detector does to each component. Its assumed quantum probability rule supplies the square. The conventional derivation starts with a single excitation and takes that square immediately. The new argument explains the choice of wave under a constraint, at considerable mathematical cost. It does not simplify the probability calculation.

## What can be tested

A separate phase comparison can see something a path label misses. Turn **every** path by a quarter cycle against bypass and compensate the forward turn with an external clock. The pure forward mark gives bright with certainty and the pure reverse mark gives dark with certainty. A switch fault or an unknown phase convention can defeat the inference. The [20-launch comparison](pathmark-check.md) is for those two calibrated examples. It cannot verify an exact minimum.

A weaker experiment can check a pair near order two. On separate randomized launches test its relative pattern and its common order. Under a total probability error allowance of .0005 per check, [the one-turn design](darkclock-check.md) requires at least 9,890 bright in 12,000 relative checks and at most four dark or missing in 3,000 common checks. The projected 97.6% power at the exact pair falls to 63.9% when the bias allowance doubles, even after adjusting thresholds. This is a proposed comparison under an assumed control model.

A tiny common shift can change every exact order while leaving all path probabilities intact and costing arbitrarily little extra. A certificate for an interval is scientifically different from proof of a discrete unit.

## What remains unexplained

| Question | Result after 52Z |
|---|---|
| Which input signals are allowed? | Unitary mode mixing and a phase-insensitive calibration are assumed. The minimum budget selects the simplest signed representation capable of the task. |
| What does the surface mean? | The minimum filling of a time history computes the expectation of absolute phase order. This is a boundary representation. Its use as a physical expense is a hypothesis. |
| Which path wins? | The calibrated measurement gives the ordinary probabilities. Its occurrence on a particular launch is still supplied by the quantum measurement rule. |
| What does one unit buy? | The result is dimensionless. Turning it into joule-seconds, transferring it to a detector and retaining an irreversible record require additional physics. |
| Has physical holography been demonstrated? | No. The construction uses a mathematical surface. It supplies no evidence of an extra time direction, a shorter physical route for light, gravity or a departure from quantum mechanics. |

## Evidence and resumption

| Question | Studies |
|---|---|
| Can a count be checked without assuming it? | [52O interior rotation](orderbit.md) · [52P signed alternatives](signedbit.md) · [52Q unknown blank](blankscan.md) |
| What can an external clock resolve? | [52R relative sector](spinread.md) · [52S interval](clockwindow.md) · [52T short turns](shortclock.md) · [52U sample cost](darkclock.md) |
| Why whole orders? | [52V many paths](manypaths.md) · [52W the wrong minimum](zerocost.md) · [52X the path threshold](fourpaths.md) |
| What task could select the wave? | [52Y common budget](commonbudget.md) · [52Z reliable mark](pathmark.md) |

Every study links its earlier sources, protocol, proof, calculations and data. This series began at local commit 7467ada1e662e5eea5f46235029846137d2438b6. From the repository root in the [pinned environment](README.md#replay) run

~~~sh
python3 -B OpticalStates/verify_pathmark.py
~~~

A clean temporary replay reproduced 50 tables and 12 figures byte for byte. No data came from a physical apparatus. Later commits are in the local research branch until synchronization is authorized.

**Next assignment, 53A.** Relax perfect labeling and the exact minimum together. Search the literature on energy-constrained communication and stability of calibrated measurements. First try a vacuum admixture and a hidden signed sector against a bound on the maximum change in **path probabilities**. Keep the phase calibration and the physical number of modes explicit. A small determinant twist has already refuted a uniform claim about exact absolute-order values.
