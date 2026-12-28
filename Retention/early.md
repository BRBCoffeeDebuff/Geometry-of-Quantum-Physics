# 31Q · When is there a genuine fastest response?

[Research record](README.md) · [Proof and measurement limits](early-proof.md) · [Prior work](early-protocol.md)

The previous [two-flash experiment](echo.md) found that the device which wins a race for one pulse can lose for another. Now remove one piece of information. Keep the transmission and polarization measurements at every frequency, but forget the short-flash histogram. Can one design win every race in that larger class?

**Yes, under the stated causal filter assumptions.** There is a device that delivers as much energy as possible by every deadline, for every pulse. It can be built from fixed mixers, delays and a loss port. This applies an established result from signal processing to the polarization measurements a surface observer could make.

![Three devices have the same frequency response in polarization. The earliest delivers 36% of a flash immediately. The others deliver only 18%. The calculation from frequency data converges to the upper bound.](early.png)

## A minimum you can draw

Fix the beginning of a pulse. On paper, try every possible continuation and calculate the total output energy from the measured spectrum. Whatever happens after the deadline cannot change what has already come out. So even the **smallest** total you can get on paper bounds the early energy from above.

Think of the possible later corrections as arrows. They can cancel some of the output, but only along directions they reach. The uncancellable part gives a squared distance. An established mathematical construction gives one device for which that amount has already emerged by the deadline. The same device works across deadlines and pulses. No wave has to consult a future boundary. The extra arrows are calculation tools.

## The difference between a bound and a law

In the example the earliest design releases 36% of all launches in the first available slot. The total success rate is 41.76%. Put a delay into one internal combination of paths and the first figure drops to 18% while the second holds exactly. Every individual frequency measurement of polarization and transmission agrees. The first possible arrival stays fixed. A longer internal wait can push the average arbitrarily far back.

The [earlier counterexample](echo.md) remains valid. Fixing a flash histogram as well can exclude the fastest design. With that additional constraint, any strict advantage for one input must be balanced by a disadvantage for another.

**What survives.** Geometry gives a meaningful distance and an attainable limit in a space of waves. The common spectrum need not describe the fastest compatible device. No principle here selects that device, turns this distance into a route through a new time dimension or explains individual photon payments. The next practical issue is that a real instrument samples only a finite set of colors.
