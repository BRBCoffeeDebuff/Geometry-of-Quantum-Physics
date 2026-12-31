# 53L · A switch that returns home can still redirect the pulse

[Proof](cheaploop-proof.md) · [Checks](cheaploop-check.md) · [Literature and protocol](cheaploop-protocol.md)

Pin the switch to the first path at the beginning and end of a cycle. During the cycle let a steady beam pass. Draw a curve around the rim of a disk, recording how much wave amplitude goes into each path at each time. Fill the disk as smoothly as possible. Can a small filling cost guarantee that most light stayed on the first path?

**No, unless something else limits the switch.** We can redirect any fixed fraction short of the entire pulse and make the cost as small as desired. The switch stays near its new direction almost all the time. It eases back toward the required starting value over a series of shorter and shorter time scales. The tiniest part of the turn gets very fast.

![The fraction redirected rises over a range of time scales. Attained costs and mathematical lower bounds both decrease with the allowed speed.](cheaploop.png)

There is a price for this trick. At a finite root mean square speed the cost cannot vanish. For example, at speed five in the indicated angular units a loop redirecting half of the pulse must cost at least about .02624. A constructed loop costs .02934. Simply repeating a fixed motion faster makes the price **increase**.

A geometric detail survives. At very large allowed speed, the leading cost uses the length of the arc through which the wave has to turn. For a half split that is 45 degrees. The result depends only on that angle and the speed limit, however many extra paths we supply. The approach to this limiting formula is slow. Use the finite bounds in a practical design.

This is a mathematical surface spanning the **switch's normalized output column**. A physical charge for controlling the switch and the action of the optical pulse would require separate calibrations. The argument does not show that light seeks out a cheap switch history.
