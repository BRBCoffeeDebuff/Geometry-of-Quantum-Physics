# 47Z · One long wave can replace a bank of readers

[Proof](onepacket-proof.md) · [Sources](onepacket-protocol.md) · [Reproduction](onepacket-check.md) · [Plan](../RESEARCH_PLAN.md)

A pulse can arrive in any of a hundred time bins. All we want is its sign. In the [last experiment](losttime.md) we let the reader prepare many matched pairs of waves. How much can we simplify it?

**One prepared wave spread over the possible arrival times suffices.** It even reaches the smallest possible starting excitation per candidate time as the number of times grows. For a pulse of coherent amplitude $+.5$ or $-.5$, that price is about **.617 oscillator quanta per possible arrival**. It is an average preparation cost, unrelated to how much the source gives the detector in a particular event.

![A plateau gives every time equal weight. Noise enters at the ends. Errors fall for a coherent superposition but rise with an extra one percent loss.](onepacket.png)

## Why the ends matter

Make the wave flat where the pulse might arrive. Every possible time now gives the same small push. Taper both ends gradually. In the spare input of the delay interferometer the noise enters through **differences** of neighboring weights. It disappears on the flat part. Making the ramps longer reduces what is left.

Use a superposition of two waves pointing in opposite directions, often called a cat state. A small push across their direction changes their relative phase. Cancel one of the two possible pushes and ask whether the measured number of excitations is even or odd. In the ideal limit one sign gives even and the other odd. This use of parity is already known. The [lower bound](onepacket-proof.md) explains why no preparation, even with a protected partner and a more sophisticated measurement, can use a smaller limiting budget here.

## A serious weakness

For 64 possible times with eight-step ramps, this calculation gives 4.37% errors. Change just one optical element so that an extra 1% of power is lost. The error rises to 30.61%. A squeezed wave with ordinary position reading is then preferable in this comparison.

The geometric simplification removes many separately prepared modes. It still assumes the ability to make a large coherent superposition and determine excitation parity. Using such a counter to explain why counters see whole units would be circular. The next question is whether the same long wave can read an **additive total** instead of a sign and what that would imply about the allowed inputs.
