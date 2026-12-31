# 26R · Could two fair bits reveal the phase of light?

[Research record](README.md) · [Prior work and test plan](chords-protocol.md) · [Proof and counterexamples](chords-proof.md) · [Previous question](adaptive.md)

Send light down one of two paths. Your instrument prints two bits, then gives a path label. Try three inputs in a random order. Use A alone, B alone and an equal coherent wave in both paths. Each bit reads 1 half the time. For the coherent wave the final path also reads A half the time. **Have we missed anything?**

Read both bits on each launch. In the simulated example they agree half the time on either definite input and about 55% of the time on the coherent input. A log of separate averages would throw that evidence away.

![Two chords on a sphere, separate and paired readings from the simulated control, and excess agreement possible with ordinary analyzer error](chords.png)

## Which promise would rule this out?

Put each pure preparation on a sphere. Height records the intensity imbalance between paths and longitude records relative phase. Pick two points and privately toss a fair coin to choose which one to send. Draw the straight chord joining the points. The **promise** is that any two such recipes with the same midpoint give identical distributions for the complete output. This is a strong assumption about mixtures. One way to motivate it is to take the usual density matrix as the entire preparation.

Now require a correct final label on both definite inputs. These two promises force the distribution of **every combination** of readings. Take the records for A alone and B alone in proportions equal to the two incident intensity shares. That mixture predicts the whole log, even though we never required the instrument to ignore phase. For a 70/30 input, if the bits agree 80% of the time on A and 40% on B, the prediction is 68% at every phase. If the final label can be disturbed, an ordinary interferometer can sample phase instead.

The [simpler fair-coin argument](chords-protocol.md#prior-work) is prior work. Here, the new question for the project was how much of the conclusion survives imperfections. The answer is surprisingly sensitive. An ordinary analyzer making a path error on just **one in 400** definite inputs can move agreement up by almost **five percentage points**. Its two bits still look fair. A deliberately nonlinear alternative with perfect final labels can do almost exactly the same when the midpoint promise is slightly relaxed.

## What a laboratory could check

A programmable two-path receiver can randomize a small mixing angle, store the path result and encode a function of the angle sign and stored result in agreement of two printed bits. It can announce the label last. Keep the raw setting, input, bits, path, missing records and timestamps on every launch. Randomize the source independently and check for setting leakage, path drift and mode mismatch. Measure the input imbalance and relative phase using separate interference calibrations. Test both poles on interleaved controls. If a binary label is compulsory, preassign a default for failures and keep a separate failure flag. A low average error must include mistakes from this rule. One cannot rescue a weak calibration by selecting successful returns.

For the one preselected agreement event the [synthetic counts](chords-counts.csv) give 55.176%, 49.985% and 50.079% for the coherent input, A and B respectively. The difference from the mean of the poles is **5.144 ± 1.531 percentage points** under the [simultaneous error budget](chords-test.csv). This rejects the joint ideal promises in this constructed example. It does not identify which promise failed. For nonzero independently bounded errors, require the lower confidence limit to exceed the [finite bound](chords-proof.md#what-is-guaranteed) with calibration uncertainty included. With a 0.25% allowance in the midpoint tests alone, that bound can be as high as 19.94 points. This particular signal would be inconclusive.

The middle panel compares a coherent wave and an incoherent mixture. Their midpoints differ. Equality of these output laws is a **consequence** of accurate final labels together with many matched-midpoint comparisons. It is never one of the calibration equalities.

## What became simpler?

The [continuous monitor](watch.md) needs a probability law for histories. Given two calibrated path responses and the promises above, its input weights need no new fitting rule. We can calculate the odds at any time by ordinary conditioning. The distribution of response times on each path is still an input. So are the sphere, preparation equivalences and the existence of one record per trial. With conventional quantum measurements assumed, the same exact result takes two lines by positivity. The argument identifies the cost of dispensing with that representation. It neither derives a single event from a wave nor gives the wave a shorter route through time.

[Reproduction and limitations](chords-proof.md#independent-checks) · [Simulation](chords.py) · [Figure code](chords_plot.py)
