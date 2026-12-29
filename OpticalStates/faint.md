# 40D · Can a detector disturb the wave less and still work?

[Previous design](adjust.md) · [Prior results](faint-protocol.md) · [Proof](faint-proof.md) · [Computation and test](faint-check.md)

**Yes, if success can become very rare.** Listening to faster wiggles in a pulse and giving the field a stronger push are different adjustments. Turn down the push while changing which wiggles the meter listens to. At very low allowed rates of false signals, two probes can still reach the best leading success law of the whole time window. Even the energy delivered to the line on empty launches can tend to zero.

There is a catch. Count how many times the experiment has to run. **Every meter of this kind that keeps a positive fraction of that leading performance spends more and more line energy per success.** This includes the misses.

![Success at three energy limits and the cost per success at falling blank rates](faint.png)

## A worked case

Use the same one-photon pulse as [40A](budgetline.md). Allow at most one signal per 10,000 empty launches. Set the added energy limit to one unit, $\hbar/\tau$ for pulse duration $\tau$. Success requires both a signal and vacuum in **all** outgoing modes after a photon launch.

|Two-probe design|False signals per 10,000 blanks|Signals per 100 photons|Successes per 100 photons|Mean energy added per launch|
|---|---:|---:|---:|---:|
|Gaussian with a mean limit|0.828|3.644|3.637|1.000|
|Finite momentum range with a mean limit|0.904|3.982|3.973|1.000|
|Finite range, limit at every setting|0.960|2.067|2.058|0.333|

These are calculated examples. The third row leaves some energy unused to enforce a simple guarantee on every possible control setting. The best performance of any single simultaneous push lies below **8.35 successes per 100** under either limit. The gap to the examples is open. The earlier fixed-strength Gaussian would add 27.08 units at the original wave shapes.

In the middle row about 99.79% of photon signals leave vacuum. Counting just those events hides the cost. Run 100 photon attempts and the meter adds about 100 units across the outgoing waves for about four successes. This ratio of averages describes the energy bill over repeated trials. It gives no fixed amount of energy to any one detector.

## When does the trick fail?

If the energy allowance falls as the square root of the false signal allowance, the best leading success is only **one part in 256** of the unrestricted leading rate for this pulse. Falling as fast as the false signal allowance itself loses the logarithmic gain altogether. The [proof](faint-proof.md) distinguishes these limits from the moderate rates in the table.

The geometry here is the way a wave history fits inside a time window. It explains why the shape change and strength change work together. The calculation uses the ordinary quantum field, a selected photon state and an assumed probe measurement. The model still owes us an explanation of the action scale, the controls and a physical record.
