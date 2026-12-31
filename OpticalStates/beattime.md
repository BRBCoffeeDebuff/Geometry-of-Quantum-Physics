# 56B · How much interference does a slow reader lose?

[Proof](beattime-proof.md) · [Checks](beattime-check.md) · [Literature and protocol](beattime-protocol.md)

Imagine two rotating arrows. One goes round once while the other goes round twice. Add their horizontal shadows and square the result. A reader that samples very quickly can tell whether both arrows were pointing up or sideways. A slower reader might miss that detail. But can it still see how the two arrows move relative to each other?

**If the only trick is averaging readings at different times, hiding every common turn costs at least 42.3% of the beat amplitude.** Here the beat is the oscillation at the difference of the two frequencies. Amplitude is measured against the same reader with a sharply specified sampling time.

Take four samples, at zero, one sixth, one third and one half of a beat period. Give them weights in the ratio **1, 2, 2, 1**. This keeps $1/\sqrt3$ of the beat while erasing the three oscillations that reveal the common angle. No shorter window works and no longer one does better. Uniform averaging for half a period gives a stronger beat but leaves a telltale oscillation at three times the beat.

![For adjacent harmonics the surviving beat approaches unity as the tones get closer in relative frequency. Four samples cancel three frequencies in the octave example.](beattime.png)

When the two arrows go round ten and eleven times instead, the best reader retains 99.16%. This is why timing can be a convincing explanation in a narrow range. Exact cancellation across a whole open band is impossible for a single finite window.

## A different reason for missing phase

A reader could sum squares of both perpendicular components in the first place. That measurement misses a common turn even when sampled instantly. The beat can then have full strength. Ordinary complex wave intensities and the usual two-mode quantum intensity formula already work this way.

Fast and slow real measurements therefore give us a test of **how the instrument works**. The time of a reading has a measurable cost in this model. It gives no new rule for which detector records one quantum.
