# 29U · Can a finite interaction keep up?

Imagine sending a wave in eight equally spaced pulses and recombining them so everything returns to one bright output. A surface begins to disturb the timing. How quickly can light appear at the other outputs?

The answer separates two descriptions that look much the same later. In the ideal exponential law, doubling a short exposure doubles the displaced fraction. In any apparatus that starts aligned and can turn the combined wave and memory only at a bounded speed, the first change is in **amplitude**. Squaring it gives a fraction that grows at most quadratically. At early times the two accounts must disagree.

![Escaping fraction and minimum possible error for an eight-time wave](speed.png)

**One output suffices for a sharp bound.** Give the whole device one unit of turning speed per inverse dephasing rate. After a quarter of that time unit, the ideal model moves **11.405%** of the signal out of the bright port. The device can move at most **6.121%**. At a slightly earlier time the gap reaches **5.383 percentage points**. No alternative bounded device can reduce that worst error. There is a way to attain it for all possible inputs, even ones entangled with an untouched reference.

The key is how the device catches up. First send amplitude toward the two neighboring outputs. Then share it among the remaining destinations as well. By time 0.625 the device can track the target exactly. Simply capping the ideal interaction and resuming its old program leaves a lasting error. In a two-time example with eight units of speed, that shortcut is still wrong by 1.56 points at time four. The best device is never wrong by more than 0.098 points.

## What the geometry buys

The coordinates in the picture are square roots of measured fractions. They form a unit vector. The shortest turn joins two observations. Following every intermediate observation can take a longer route. With eight possible times and four units of waiting, the direct turn costs 0.982 radians. The actual route costs 1.083. With only two or three times, the two costs agree. Ordinary quantum mechanics gives the same result by evolving a wave plus an auxiliary memory. The picture makes the minimum cost visible without knowing the microscopic memory.

There is a limit to this explanation. The distance is in **the space of possible output patterns**. It says nothing about how far a photon traveled. A holographic receiver could compare the returning time pattern to a stored reference. Reading a pattern differs from creating a lasting label for one arrival. This calculation concerns only the returning wave. An external random source can also scramble phases and keep no arrival label. Charging all of its motion to the same speed budget matters.

## A possible test

Send the eight-pulse superposition through a calibrated lossless emulator, recombine in the fixed Fourier basis and count launches with a detection in one of the seven initially dark ports. A bright-port count and a missed event both contribute zero to this statistic. Log them separately. Use heralded single excitations for the binomial design. An intensity experiment needs its own uncertainty model.

With independent launches, dephasing rate and interaction bound fixed in advance, and total adverse probability errors bounded by 0.002 on each side, **49 or more such detections in 539 launches** rejects the stated speed cap and preparation together at size 0.745%. Power against ideal exponential dephasing is at least 95.12%. Independently check input alignment, all controls and uncontrolled couplings, the time origin, the rate using longer exposures, loss, false counts and multiple excitations. The numeric design applies only if these bounds hold. A 10% initial mismatch alone makes a motionless device look too fast in about 78% of simulated experiments. No fit or selection over exposure times enters the test.

The result is a conditional resource limit, with simulations. It neither measures the bound on a real bath nor supplies a new value of Planck's constant. It takes the dephasing law, clock, Born readout and ordinary joint evolution as inputs. No physical experiment or distinction from quantum mechanics is claimed.

[Mathematical argument](speed-proof.md) · [Search and predeclared tests](speed-protocol.md) · [Reproduction record](README.md#29u--how-fast-can-the-returning-wave-change) · [Earlier ideal timing model](when.md)
