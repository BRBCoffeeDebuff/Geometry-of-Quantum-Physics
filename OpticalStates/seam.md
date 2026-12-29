# 37S · Join a pulse to its mirror image

[How this fits](chain.md) · [Proof](seam-proof.md) · [Instrument and simulations](seam-check.md) · [Prior work and protocol](seam-protocol.md)

Draw the running integral of a light signal along the edge of a sheet. Let the interior settle so the sum of the squared slopes is as small as possible. The edge fixes the whole interior. This is the version of holography used here.

**Can we cut the sheet down the middle, then put the two halves back together and get the law for comparing two pulses?** The answer depends on what we put along the edges and what we mean by comparing.

## Two pulses that never touch

Take one triangular trace. The actual signed field is positive during the climb and negative during the descent. Put its reflection on the other side of a pause. We can either keep the reflected triangle upright or turn it upside down. Both complete signals carry the same energy.

![Mirrored and inverted triangles and the corresponding probabilities of silence as the gap varies](seam.png)

With the upright pair the sheet can stay high over the gap and avoid some steep slopes. An upside-down pair has steeper slopes. The model assigns different chances of silence to these histories, **14.20% and 12.90%** in the example. Treating the two time slots as independent would give 13.53% in both.

Conventional coherent-wave counting with the specified frequency response already predicts this effect. The signs change how the energy is distributed among frequencies. The count weights energy by inverse frequency. A narrow band can even reverse the difference. This test does not require a future pulse to influence an earlier record.

## The obstacle

For a probability map made of unit arrows, a pulse has to match itself perfectly. Joining two halves initially gives a weight that need not equal one for identical halves. Normalize it by the two self-comparisons.

* Keep the reflected primitive upright. We get a valid map, but it measures how much the two halves affect each other across the cut. Move the same pulse away from the cut and it becomes almost indistinguishable from silence **on this map**.
* Invert the reflected primitive. The proposed normalized match with silence becomes greater than one. That sign cannot define this probability map.

The original optical comparison with silence stays at 36.79% throughout the translation. In our example the first normalized map gives 97.62%. This gap is a failure of an identification we wanted to make, even with perfect data.

There is a different construction that gives the optical comparison exactly. Overlap two Gaussian profiles displaced along the **whole boundary**. It works because we put the full distance and a scale into both profiles. The joining operation by itself picks neither that scale nor the interpretation of a weight as a measured probability.

The result is a real geometry. To explain interference between paths we also need a rule for complex phase. The next question is whether the way the joined weight changes with separation can supply it.
