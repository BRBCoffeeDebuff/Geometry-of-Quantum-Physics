# 39B · How a simple sweep meets the limit

[One signal](one-signal.md) · [Why there is a ceiling](band.md) · [Screen](chirp-protocol.md) · [Proof](chirp-proof.md) · [Test and replay](chirp-check.md)

**A single sweep of pitch can get as close as desired to the best possible average.** It pays in time. Halve the strength, take four times as long. Keep the time integral of squared strength fixed. No single finite pulse reaches the ceiling exactly.

Picture a row of receivers each tuned to a slightly different pitch. On each trial we prepare one of them at random. As the pitch of the control rises, first one then another would respond. Give each pitch the same sweep speed. Deep inside the band every receiver experiences the same passage, just at a different moment. That makes the average predictable.

Try the ends of the row. The lowest pitch is there when we switch on. The highest is there when we switch off. How much of a passage does either actually see?

![The average of a long sweep approaches one half. A sweep stopping at the edge gives only about 0.146 at that edge. Extending the sweep changes the edge response.](chirp.png)

For the chosen budget the best possible average is **50%**. A sweep that runs exactly from the lowest pitch to the highest eventually reaches that average, but either endpoint tends to just **14.64%**. In a numerical run at strength 1/128, the average is 49.16% and the two edges each give about 14.21%.

## A small repair and its cost

Start a little below the lowest pitch and end a little above the highest. Let the extension shrink as the pulses get weaker, but keep it large compared to the strength. Then **every** receiver in the band approaches the same 50%, including both endpoints. At finite time the repair can cost average performance. For the long run above, the wider sweep gives 45.88% on average. An edge can even overshoot. The dashed line at 50% bounds the mean.

Keep the same strength and duration but shift the whole sweep up by a quarter of the range. Now it covers only three quarters of the original band and the mean tends to 37.5%. Keep the pitch fixed and the mean tends to zero. At the shortest trial in the table the fixed pitch actually beats the sweep. These are limiting statements with a real cost in time.

## What the geometry earned

The [boundary argument](band-proof.md) ruled out all better averages without a search over pulse shapes. A straight line on a pitch-versus-time plot reaches that limit. The familiar two-state quantum calculation is short. Each interior crossing gives the Landau–Zener transition probability, set by the squared coupling divided by the speed of the crossing. [The longer proof](chirp-proof.md) checks why all the extra momentum states can be neglected for that probability in this limit.

The calculation takes a quantum of light and a prescribed exchange as inputs. It predicts the fraction of launches that transfer one step. Equal probabilities still allow different phases. A receiver that preserves the original waveform must pass a further interference test.
