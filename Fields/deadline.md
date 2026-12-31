# 26P · Can a smooth curve hide a deadline?

28 December 2026 UTC · [Research record](README.md) · [Prior work and test plan](deadline-protocol.md) · [Proof, counterexamples and audit](deadline-proof.md)

**Yes.** Imagine watching interference fade. Its amplitude halves in the same time over and over, as in ordinary exponential decay. It is tempting to conclude that the device extracts information at a steady rate. Here are three devices that draw that same curve.

1. **Steady monitor.** All trials use one constant strength.
2. **Smooth mixture.** A fair coin selects one of two gently varying strength schedules. One fades a little faster and the other a little slower.
3. **Random deadline.** Each trial has a privately set finishing time. The monitor gets stronger as that time approaches, then switches off.

In the last model alone, a continuous record becomes exactly certain in a finite time. The price is severe. The monitor needs **infinite accumulated measurement strength** by its deadline. This is a mathematical counterexample to an inference from averaged data. No real apparatus with these resources has been established.

![The same launch curve, three different responses to restarting a wave and the fraction of ideal records reaching certainty](deadline.png)

## The shortest example

Use the time it takes the ordinary interference amplitude to fall to about 37% as one time unit. Pick a deadline by adding two independent waiting times, each with the usual exponential law and mean one. Until the deadline let interference fall **in a straight line** toward zero. After the deadline it stays zero for that original input.

Averaging all these straight lines gives the exact exponential curve. In fact the devices agree for every two-path input on every uninterrupted measurement of the wave alone. After one time unit 26.42% of ideal deadline records have become certain. The steady monitor has reached exact certainty on none. Both can already produce highly confident reports.

This resolves an apparent conflict with [the continuous speed limit](watch.md). That argument requires a bound on strength even on unusual trials. A rate measured only by averaging from launch does not supply it.

## The smallest experiment that exposes the difference

Let the monitor run for one time unit. Replace the wave with a fresh equal superposition while leaving the monitor alone. Wait another unit, recombine the paths, and count how often the constructive port responds. Compare to the same wave and duration on a freshly started device. Include every trial.

| Model | Fresh | Already running |
|---|---:|---:|
| Constant strength | 68.39% | 68.39% |
| Two smooth schedules | 68.39% | 66.07% |
| Random deadline | 68.39% | 72.71% |
| Deadline with strength capped at 256 times the reference rate | 68.44% | 72.90% |

In some runs the original deadline has already passed. The monitor is off, so the replacement wave retains all its interference. Our [simulation](deadline-rates.csv) found a 4.19 percentage point difference for the ideal deadline model, in agreement with the predicted 4.32 points. No hardware measurement was made.

The capped device is the most informative failure. Its restart signal survives even though reaching exact certainty is now impossible. A restart signal tells us to look for memory, drift or disturbance from the reset. It cannot establish physical collapse.

## Can a controller pass every scheduled check?

A controller designed around a known finite timetable can draw a fresh local deadline in each interval. If the experimenter only intervenes at the scheduled times and has no access to the monitor, even a sequence of carefully chosen quantum tests gives the ordinary statistics. A different choice of intervals can expose the construction.

There is also a [positive identification result](deadline-proof.md#4-what-a-collection-of-restart-experiments-can-identify). For rate schedules chosen independently of the wave and unaffected by the experiment, exact agreement on all intervals down to arbitrarily short scales forces a steady rate. With a known hardware cap, finite data give a weaker quantitative bound. A fixed error in every short measurement can accumulate faster than the benefit of finer sampling.

**What this means for geometry.** The same wave evolution visible in one experiment admits several different assignments of elapsed evidence. A choice of faster clock can move an infinite limit to a finite laboratory time only by paying for the speed increase. Writing a new time coordinate cannot supply the measurement energy, the probability law of the records, or the missing mechanism that selects one of them.
