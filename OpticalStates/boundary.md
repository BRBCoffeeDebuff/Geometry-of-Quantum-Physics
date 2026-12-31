# 36D · Can one reference cover a whole field history?

[Proof](boundary-proof.md) · [Measurements and calculations](boundary-check.md) · [Prior results](boundary-protocol.md) · [Research plan](../RESEARCH_PLAN.md)

Record a wave around a periodic boundary. It can oscillate once per period, twice, three times, and so on. In [the minimum-surface picture](../ActionScale/boundary.md) the edge determines a smooth interior. That is a useful form of boundary encoding. A different question is how much the edge can tell us about a device that acts on **any** incoming wave or quantum signal.

**Even a reference that contains every harmonic has a severe precision limit.** With one or a few modes, [a suitable reference](probe.md) turns an error bound on its output into a power of that error on other inputs. With every positive harmonic present, no positive power works for unrestricted devices. In the best case, doubling the number of reliable decimal places on the reference eventually halves the largest possible missed difference at fixed mean signal energy. This is an asymptotic statement about probabilities. It promises no particular laboratory precision.

## Why the number of ways matters

One unit of energy can go into the fundamental mode. Two can go into two excitations of that mode or one excitation of the next. At energy 12 there are already **77 different patterns**. A reference with limited total probability cannot put much weight on every one of them.

Now imagine a device that reverses the sign on just one pattern. The change can be hard to see on the reference. But a different signal can interfere that pattern with empty space. Even a small probability gives a larger interference amplitude because the amplitude is its square root.

![An input aimed at one pattern changes its plus probability from 77.64 to 22.36 percent. The graph on the right compares examples of missed changes with upper bounds given full joint reference precision.](boundary.png)

For example, use one excitation of harmonic 12 with probability $1/12$, in coherent superposition with vacuum. Its mean energy is one fundamental unit. The sign change moves a balanced reading from **77.64% to 22.36%**. On the proposed general-purpose reference the same device can change the probability of any one event by at most **0.444 percentage points**. This example compares two deliberately different sources. The actual preparation and phase readout are substantial requirements.

## What information is on the boundary?

We can protect against the worst hidden change by assigning probability to each energy and dividing it equally among all patterns at that energy. Keep coherence between the signal and a separate reference copy. Let the weight of each energy fall as an inverse cube. The mean stays finite. The [proof](boundary-proof.md) shows that this design attains the best possible leading precision at very small errors. The usual thermal pair loses sensitivity faster.

A finite frequency band changes the answer. Only finitely many harmonics remain. A measurement window of finite length alone does **not** impose such a band. And imposing periodicity here is a model choice. It does not imply that light repeats its history.

This is an optical limit on testing a boundary description. It assumes an already quantized free field, unrestricted devices and access to joint probabilities. It supplies neither a quantum of action from the minimum surface nor a gravitational holographic law.
