# 39U · A good amplitude meter misses most single photons

[One signal](one-signal.md) · [Prior results](recognize-protocol.md) · [Proof](recognize-proof.md) · [Rare alerts](recognize-rare.md) · [Checks](recognize-check.md)

**An amplitude meter and a photon counter answer different questions.** In the [last experiment](matched.md), light carried a signed number. A smooth curve served both to send the number and to listen for it. Now give the very same meter either vacuum or **one photon** in the optical mode of that curve. Ask it to report which arrived.

A single photon has no preferred sign of the electric field. Its readings tend to lie farther from zero, but the two distributions overlap almost everywhere. If we want very few false alarms, we have to wait for unusually large excursions.

![The vacuum and photon readings largely overlap. The best pointer measurement recognizes about 1,218 out of one million single-photon inputs.](recognize.png)

## Change just the final reading

Allow 100 false alarms in expectation per million blank trials. Here is how many of a million separate photon trials the meter recognizes on average.

| How we decide | Hits per million |
|---|---:|
| Read only the pointer's level in a basis adapted to blanks | 771 |
| Read its position and take both tails | 1,151 |
| Allow any measurement on that same pointer | 1,218 |
| Read the coupled field component with no pointer noise | 1,340 |
| Count the entire incident optical mode ideally | 1,000,000 |

The last comparison grants access to the complete mode. Recovering it requires more than this one timed coupling. The exact numbers are predictions for a specified state and instrument. The third line uses [a bound covering all measurements](recognize-check.md) of this pointer, including ones we have no simple way to build.

The extra information in the third line comes from relations between different pointer levels. Measuring only the level loses those relations. Yet even the best use of them misses over 99.8% of the photons. No final processing can restore the field components this instrument never collected.

## One more trap

A fixed **average** energy for running the meter permits a lottery. Spend very little on most attempts and occasionally make a much more precise measurement. Keep every attempt in the denominator. The [low false-alarm limit](recognize-rare.md) changes even with the same average energy. The benefit can occur at rates far too small to check in a laboratory.

This study assumes the existence of a one-photon preparation and the usual quantum probabilities. A positive report tells us about the incident state. It does not certify that the meter absorbed a photon. In fact, without sorting by the report, this meter adds the same mean energy to the line on both inputs. What the outgoing wave contains on the successful trials is a separate physical question.
