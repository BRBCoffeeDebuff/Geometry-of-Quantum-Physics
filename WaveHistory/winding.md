# 27Z · A turn that cannot be hidden between checks

[Research record](README.md) · [What was already known](winding-protocol.md) · [Proof](winding-proof.md) · [Random-stop experiment](winding-test.md)

The [previous clock](ticker.md) passed its final check and lost three quarters of its match halfway through. Was that just a bad choice of motion? Let each output change its phase however we like. Demand only that the clock finish with the correct relative phase. Give all four input labels equal status.

**Some input must still lose at least three quarters of its encoded signal at some instant** in the equal-weight device with independent phase shifters. It may happen earlier or later. Adding one interaction between outputs can remove the excursion entirely.

![Two slow paths optimize different measures of loss. A faster motion escapes five inspections.](winding.png)

## What is missing?

Prepare one of four labels. The [encoder](edges.md) splits the wave into four coherent components, each with one quarter of the energy in distinct modes. The decoder knows how those four components line up. An intact message goes entirely into the designated output space. Components out of step can emerge in the other modes of the decoder. This is the loss measured here. The full device is lossless.

Why must something get out of step? Each input label uses all four settings of each local shifter once. Add up the **unwrapped** phase changes of its four components. The answer is the same for every label. Yet the final operation must leave opposite signs on two groups of labels. Those facts are compatible because the decoder cannot see a full turn. Somewhere two components of one label must have made a different number of turns. They have to point opposite ways at least once. At that moment two equal arrows cancel. The other two can give at most half the original amplitude, hence one quarter of the original matched power.

The same four-arrow pattern occurs in [published work on entangled optical modes](https://arxiv.org/pdf/1711.01890#page=2). Here the shared controls force at least one label through it. The [weighted result](winding-proof.md) says exactly how a faint component can carry the whole turn at much smaller cost.

## Which path is shortest?

Take a clock whose components can make at most one and a half turns relative to one another in the allotted time. In separate runs interrupt it at a random time, without warning the controller. Here are two ways of finishing the same operation.

| What we minimize | Largest loss on any label | Mean loss over labels and interruption times |
|---|---:|---:|
| Keep the worst moment as small as possible | **75%** | 25% for this path |
| Keep the average as small as possible | 100% | **16⅔%** |
| Allow a joint control on two outputs | 0% | 0% |

The second path leaves two labels alone and makes the other two carry the relative rotation. The proof shows that **no independent phase path can attain both minima** in this equal-weight example. With weights 45%, 32%, 20% and 3%, the first design can instead minimize both, with peak 11.64% and mean 3.88%.

The rightmost picture uses a faster device. It fits its whole turn between two inspections. Even a hundred perfect snapshots are unconvincing without some information about the permitted speed.

## What does this teach us about light?

The geometric picture explains why a continuous motion can leave an observable trace even when its endpoint looks exactly right. This supplies a test of a particular mechanism for an encoded clock. A stationary phase arrangement, a moving reference and a clock controlled jointly can all change the answer. The trace is a dimensionless **fraction**. Doubling the classical input amplitude multiplies every measured energy by four and preserves the fractions. Nothing here fixes how much action one detector takes from a wave.

The geometry lives in the relative phases of a small set of modes. Conventional wave theory gives these same numbers by adding complex amplitudes. The argument finds the best possible paths without simulating every control. It does not establish a rule requiring nature to choose either minimum.
