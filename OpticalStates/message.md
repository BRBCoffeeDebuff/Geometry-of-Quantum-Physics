# 39O · Five bits for a return pulse

[Research plan](../RESEARCH_PLAN.md) · [What was fixed before the calculation](message-protocol.md) · [Proof](message-proof.md) · [Run the controller](message-check.md)

A transmitter hears one second of a wave. It has the next second to send a reply. Suppose it is rewarded for cancelling the slow oscillations of the complete signal, and charged for the energy it spends. How much must it remember when the first second ends?

**Five yes-or-no answers suffice. Four cannot always work.** This counts only the information passed across that instant. The receiver knows the clock, the task and the library of possible replies in advance.

## Why there is a small number at all

We found that [the exact best reply identifies every detail of the earlier wave](encode.md). But changing a fast ripple can alter the reply by almost nothing. If our aim is to act well, trying to recall the entire wave wastes effort.

Weight the heard signal in two different ways and total each one. Those readings locate a point in a very flat oval. Mark 32 spots, each with a prepared reply. Send the number of the nearest spot. We can space the spots farther apart near the tips, where the unmeasured part of the wave has less effect. The [proof](message-proof.md) budgets even the variations too fast to show on a sampled trace.

![Two rows of waveform choices cover an ellipse. Equal spacing leaves three bounds above the cost target. Varying the spacing brings all eight bounds below it.](message.png)

Why can't four bits do as well? We prepared [18 possible histories](message-pack.csv) whose ideal replies are so different that any acceptable reply fits at most one of them. Four bits have only 16 patterns. We know the minimum number of distinct replies lies between 18 and 32. This settles the number of bits for a fixed-length message.

## Try a reversal

Send a field of $-1$ for half a second then $+1$ for the rest. Use the normalized energy and time units below. Doing nothing costs about 0.004664 more than the best available ending on a 1,024-bin grid. Message 22 (binary 10110) cuts that gap to about 0.0000505. A surprise in the [test table](message-demo.csv) is that on silence the machine sends a small wave. It is optimized to meet a uniform tolerance. It can do worse than doing nothing on some inputs.

## What the result depends on

Both segments have zero signed area. The heard wave has energy at most one. The cost is optical action, which weights spectral energy by inverse angular frequency, plus one eighth of the reply energy in unit-duration coordinates. The allowed excess over the best possible cost is 0.0001. The guaranteed upper bound is below 0.000095. This is an **absolute** tolerance. The exact optimum or a different price or waveform class poses another problem.

The device still needs a signed field measurement, two integration circuits or their equivalent, a clock, a power supply and fixed templates. A classical waveform processor has the same geometry. A time cut with an externally chosen task tells us something concrete about information at a boundary. It supplies no gravitational area law, fundamental capacity for space, unit of quantum action or individual measurement record. The next question is how accurately one unknown optical pulse lets a device read the two coordinates in the first place.
