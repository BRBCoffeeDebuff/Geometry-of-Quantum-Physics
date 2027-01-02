# Can a surface record the answer before the question?

[Research plan](../RESEARCH_PLAN.md) · [A time history of light](one-wave-many-readers.md) · [Known source](one-message.md) · [Experiment](fivescores-check.md) · [Reproduce Notes 49U–49Z](README.md#replay)

**The answer depends on what crosses the surface and what has to be recovered later.** Consider a surface across the apparatus at a time after a wave arrives but before the measurement basis is chosen. Ask whether a measurement there could save only ordinary classical data and still give every required later outcome distribution.

## Two versions of the same question

If a known source is always prepared the same way, three readers can [share a message](allangles.md) and imitate all the sign probabilities of our source. They can choose any three phase settings independently. Even a record that looks complicated can have a classical explanation tailored to the preparation.

Now pass the device **one unknown qubit** without its phase label. The readers can all be asked to check the same phase component. Their only choices are two perpendicular axes. Can one earlier measurement prepare an ordinary file that answers either request? With good enough registration it cannot. Even an arbitrarily large file and a decoder that learns the choices together will fail.

This is a useful distinction for holography. A boundary description that reproduces one preparation can fail when it must accept an unknown state. The calculation tests a physical restriction on the encoding. It permits a quantum state at the boundary in the conventional description. It does not infer the dimension of spacetime, a gravitational dual, or a path length from the sign data.

## A picture to keep

An earlier measurement outcome has an arrow of length at most one in the phase plane. Reliability about one direction uses part of its length. A highly reliable answer in that direction leaves little for a perpendicular one. When gathering the answers, we should pay attention to how often each kind of record occurs. A perfect answer half the time can come from guessing which axis will be asked about.

![When all the records can come from an earlier measurement](onebound.png)

The figure uses the [specified three-output channel](phaseprice-proof.md), two common perpendicular settings and independent registration at three readers. Visibility loss occurs inside the device being imitated. On the right the two possible answers are coupled in one classical file. No launch requires performing two incompatible measurements together.

| Information retained | Conclusion for the same apparatus |
|---|---|
| A single sign or majority, two aligned settings | [A classical file suffices](unanimous-proof.md) for either summary in isolation. |
| Whether everyone agreed, and on which sign | At perfect visibility and registration the file [fails by a finite margin](unanimous.md). |
| All eight complete patterns | [Even the split vote](splitvote.md) moves the limiting visibility, from .90548 to .90156 at perfect registration. |
| All 27 patterns, including missing signs | [One inequality](onebound-proof.md) gives the exact answer at every efficiency and visibility for this channel. |
| Three different axes, rotated together by 30° | [Six very reliable directions](sixrays.md) give another proof that an early classical record fails. |

## What would be worth measuring?

Use the [fixed five weights](fivescores.md), two choices and four diagonal test inputs. At 80% registration per reader and .995 device visibility the score should average .319709 against a classical ceiling of .292893. The [prospective design](fivescores-check.md) requires 189,843 independent launches and verified error allowances. That is a design calculation. No apparatus was run. The forecast is the ordinary quantum result.

## Is the geometry getting simpler?

For predicting signs directly, the quantum calculation uses one qubit, three specified channel operators, a choice of analyzer and a projection rule. The loss forecast adds a per-reader registration probability and a visibility factor. For the known source, the local construction needs thousands of stored instructions and arbitrarily fine corrections. It makes no extra prediction.

For deciding **whether the entire file could be classical**, the geometry does simplify the calculation. Five rates and five contrasts reduce the 27 records to one scalar condition. Its proof uses two perpendicular components of a unit disk. That disk comes from positivity of qubit measurements. The shortest history over time in the [light-pulse study](wholephase.md) gives a useful wave profile, but we have no derivation of this disk or the action unit from that minimum.

The next question is how often anything quantum must actually survive until the choice. First define the cost of allowing a quantum memory on some launches and only classical data on others. Compare the known resource measures before treating such a cost as a property of a physical surface. Information needing to survive a delay does not by itself specify the energy or action stored during that delay.
