# 32C · What the double reports tell us

[Research record](README.md) · [Screen and predeclared test](partner-protocol.md) · [Proof, instrument and checks](partner-proof.md)

**Retire the 70% single-report rule if the optical signal can depend on the partner station.** In the same four-station experiment an ordinary wave with a small clue about the other address can give exactly one report more often than the specified photon source.

There are two questions a detector might answer from its local light. Did the pulse come through the first or the second arm? Which of the three other stations also got a pulse? The [previous test](blur.md) allowed information about the first question alone. The [earlier optical design](../Absorption/shuffle.md) also considered the second. The distinction changes the answer.

## Four stations and a small clue

Pick two of the four receivers at random. The receivers can share a plan before the choice. In this example a random two start out inclined to flash and the other two stay quiet.

* Four pairs out of six have one of each. Their light gives no cue to change the plan. Exactly one flashes.
* The other two pairs receive slightly dimmer light. Even through the private filters, the dimmest fifth of the range reveals that a receiver is in a like-minded pair. On that cue it reverses its answer.
* In a like-minded pair the two cues are independent. Exactly one reverses with probability $2(.2)(.8)=.32$.

Over all pairs this gives $(4+2\times.32)/6=77.33\%$ single reports. Even the chance that one particular receiver fires can look the same across partner choices. Randomly permuting the two groups before each launch hides their membership.

![The original single-report test fails, while subtracting double reports separates the specified predictions at a bounded amount of partner information](partner.png)

## An earlier, simpler remedy

Count one point when just one selected receiver reports, zero when neither does, and **subtract one** when both report. Divide by every launch. This uses the selected-station part of the [30N–O comparison](../Absorption/shuffle-proof.md#sharp-bound-from-the-four-site-geometry). The extra cost is a change of arithmetic. The instrument already recorded the necessary bits.

| Model | Neither | Exactly one | Both | Mean points |
|---|---:|---:|---:|---:|
| Classical strategy above | 11.333% | 77.333% | 11.333% | .6600 |
| Coherent light of the same mean photon number as the test source | 47.409% | 42.890% | 9.701% | .3319 |
| Reference source with 97% single photons | 25.931% | 73.778% | 0.292% | .7349 |

The first strategy reaches the **maximum** classical score in the stated family. The reference exceeds it by .07486 points per launch. This survives the same amount of conditional input variation as in the earlier example, now allowing variation with either address or arm. The two-thirds single-report ceiling still holds under the narrower two-role assumptions of 32B.

## One fresh check

The new simulated source gave 4,228 quiet trials, 12,101 single reports and 55 doubles. Its mean was $(12101-55)/16384=.73523$. The classical strategy gave 12,690 single reports and 1,905 doubles, scoring .65826. The reference exceeded the fresh cutoff of .70. The classical example exceeded the **old** cutoff on singles alone. These simulated samples were generated after fixing the comparison. [All counts](partner-test.csv) · [Unselected and local records](partner-local.csv)

The test still needs independent private controls, a limit on **all** information about the choice reaching each receiver, and checks of every station. A shared filter setting or a polarization label can invalidate the conclusion. Raising the pair contamination to 10% also removes the planned power guarantee. [Failure cases and tolerances](partner-proof.md#instrument-and-precision)

**Decision.** The picture helps choose which failures to count. Ordinary quantum mechanics directly predicts the rates. A device sending one whole particle to one output with the right probabilities also agrees on these data. Neither proposal explains from geometry alone why one action unit was available. End this sequence of detector-response variations here. The next question is what energy or boundary measurement could make the unit itself testable without assuming one carrier per launch.
