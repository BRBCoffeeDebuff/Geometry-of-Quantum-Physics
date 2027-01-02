# Does the dial see steps?

[One pulse](../ONE_PULSE.md) · [Previous guide](how-to-test-an-empty-channel.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

Imagine a device that raises a wave's frequency. On one path we raise it and then wait. On another we wait and then raise it. The two waves finish at the same frequency. The first wave has spent more time ticking faster. Subtract them and the extra rotation is visible.

A half-cycle is the time needed for **one calibrated increment** to build up half a turn of relative phase. If the change is x increments and the chosen wait gives angle $\theta$ per increment, the two amplitudes differ by the chord between $1$ and $e^{i\theta x}$. The usual interference calculation gives the same signal in a line, the squared chord divided by four. A binary control can report this as its warning probability. The frequency change, phase reference and rule for reading the control are physical inputs.

## Try the dial

Suppose a device admits at most seven increments. Three jobs sound similar.

| Job | What suffices within a half-cycle | What can go wrong |
|---|---|---|
| Warn at least half the time on every positive integer | Two equally likely waits, one quarter and three quarters of a half-cycle | Four increments warn every time. Doubling the warning rate can overestimate occupancy. |
| Warn exactly half the time on every positive integer | Four equally likely waits at the odd eighths of a half-cycle | At eight increments the warning rate jumps to one. The first design gives zero there. |
| Establish integer spacing against all distributions in the allowed interval | Fourteen **separate exact rates** at distinct positive waits | With fewer, a smooth distribution can reproduce all the readings of a source using every integer. |

[The first two designs](finitewait.md) require the integer premise. [The third test](shortangles.md) challenges it. Even recording the four settings separately in the second experiment cannot settle the third question.

## Why exact answers can mislead

![A smooth imitation of three integer readings, and the price of finite precision](shortangles.png)

On the left, predict what the fourth wait will do from the three green dots. The blue curve comes from equal chances of zero, one and two. The orange curve comes from four small continuous ranges. They agree at the three dots. A fourth reading at .88 half-cycles separates the two by less than one percentage point. A complete turn gives a gap of about 59 percentage points in this example.

On the right the challenge is stronger. One source always chooses whole steps, the other always lands halfway between them. As the allowed range grows, their populations can be arranged to make their warnings nearly identical throughout the short window. With a seven-step ceiling even the best wait separates the two examples by only about **61 warnings per million launches**. The ordinary fluctuation of a million fair binary trials is about 500 warnings. Choosing each wait after seeing previous results cannot improve on the half-cycle test for this pair, at equal launch count.

## What this teaches us about the larger proposal

Time gives a geometric angle when the rate is known. A shortest distance between two wave histories does not specify the distribution of rates. Encoding the waves on a boundary could give access to their relative phase. It would still require a rule tying the boundary rotation to a measured energy or action. Rescaling the action assigned to each increment leaves every dial reading here unchanged.

The simpler physical calculation is still ordinary interference. The extra benefit of geometry is an account of which spectra those interference measurements can distinguish. The next question is whether a different coherent probe can do better with the same available rotation. All figures and counts here are predictions or numerical checks.
