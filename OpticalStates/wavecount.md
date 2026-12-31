# 41B · Can a clean charge transfer give one wave quantum?

[The least disturbing pulse](onepole.md) · [Prior work](wavecount-protocol.md) · [Derivation](wavecount-proof.md) · [Checks and experiment](wavecount-check.md)

A filled electronic channel can send a single particle to another channel and leave exactly one vacancy behind. Now listen to the waves in the electron density. If those waves are converted faithfully into radiation, will a photon counter always see one photon?

**No. For the cleanest transfers of 41A, the chance of exactly one counted density quantum is at most $(1+1/e)/2$, about 68.39%, for the linear receivers studied here.** Even this limit requires access to increasingly slow waves. With two channels and a filter that treats each frequency separately, the best ideal rate is about **64.19%**. A physical converter would need separate calibration. These are predictions inside conventional quantum theory.

![Exactly one detected wave versus frequency threshold, with predicted blank, single and multiple counts in a test with loss.](wavecount.png)

## Why changing the channels matters

Turn the channel analyzer before the waves are measured. There are two possibilities.

* The particle and the vacancy appear on the **same** channel. There is no net transfer in this basis. Their matched time profiles make exactly one density quantum across the channels. Some of it may fall below the detector threshold.
* They appear on **different** channels. The detector then sees oscillations like those of a coherent wave. The number fluctuates. For a Poisson count, exactly one is most likely when the mean is one. Even there it occurs only about 36.79% of the time.

Because the two original directions are perpendicular, at most half the weight can be in the first case. Turning a two-channel analyzer by 45° reaches that half. This argument predicts a ceiling before choosing any filter shape.

## What would be measured?

Count every preparation, including silence and multiple detections. Set the lower angular frequency to one quarter of the reciprocal pulse width. With 80% efficiency above that cutoff, turning from aligned channels to 45° changes the predicted one-count rate from **36.57% to 54.68%**. No charge measurement is needed to select events. A detector reporting just whether it fired cannot separate the last two bars.

The geometry explains a clean waveform and why a rotation can help. The standard calculation uses an ordinary superposition of one-particle and one-vacancy directions, then the usual description of electron density waves. It is shorter for predicting counts. The result rules out a particular route from a minimum time-history cost to exactly one detected wave. A nonlinear receiver, a charge-sensitive readout or a different source would need a new calculation.
