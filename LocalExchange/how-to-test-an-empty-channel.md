# How to test an empty channel

[One pulse](../ONE_PULSE.md) · [Previous guide](one-port-and-one-amount.md) · [Research plan](../RESEARCH_PLAN.md) · [Record and replay](README.md)

**Two readers keep agreeing. Where could the second reader have learned the answer?** The [previous experiment](passedwave.md) compares the wave between them on independent launches. If that entire signal is always the same pure wave, a fresh second reader has no way to repeat a variable amount perfectly.

The word **entire** matters. Picture a switch traveling beside the wave. The two positions cost the same energy. The first reader copies the position. The second reader uses it to choose whether one quarter or three quarters of the incoming energy goes into a local store. The remainder goes into a different store. Every launch can conserve energy. Every visible wave can agree perfectly. The switch still carries a message.

## Two ways to check the missing signal

**Check its energy.** If a hidden carrier has just one quiet state and everything else costs at least one unit of energy, an average expenditure below .05 units puts the carrier outside its quiet state at most 5% of the time. [The full calculation](quietspace.md) gives an exact limit on what can be hidden when several energy levels are known. Ordinary correlated labels reach that limit. Multiple quiet positions defeat the simple energy test.

**Try a delay and a frequency change.** On a suspected optical path, even a very slow wave can carry a message. It barely changes over a short wait. Raise all frequencies and it becomes easier to recognize the change. Some unusual waves nearly reproduce themselves after the shift. These have many higher-frequency components and are vulnerable to the delay comparison.

![The delay and frequency test and its worst-case wave ladders](delaylift.png)

Give a separate control two branches. On one branch leave the signal alone. On the other either wait for a randomly chosen time or increase every frequency. Recombine and read the control at the output that would be dark for identical branches. The detection probability measures one quarter of the squared distance between the two wave histories. In [the separate test](delaylift.md), a particular continuous distribution of waits guarantees at least a 19.0983% warning probability whenever the channel is occupied. The longest wait is half a cycle of the frequency increase.

A known interference effect gives an even shorter calculation if the instrument can perform both operations coherently on both branches. Put the delay first on one branch and last on the other. If the frequency rises by one cycle per second, waiting half a second after the change adds half a cycle relative to waiting before it. Averaging the signed interference over a uniformly chosen wait up to that half cycle gives zero for any positive integer multiple of the change. That makes the control warn half the time on occupied states, **assuming** that integer rule.

## What would fool the apparatus?

A finite list of waiting times can repeatedly sample the same part of each cycle. On a grid of 17 waits, the [broken control](delaylift-broken.csv) drives the warning rate down to .0135% for one allowed input. A device that misses one polarization or another hidden label can also fail. A realistic guarantee needs a measured bandwidth or occupation limit, or a calibrated time distribution and converter across every admitted mode.

The timing experiment has traded a known energy gap for trusted access to the signal and energy to change its frequency. It is a way to check an assumption behind the two-reader argument. It gives no independent evidence of a shorter route for light through spacetime. It also leaves the physical source of the action scale open.
