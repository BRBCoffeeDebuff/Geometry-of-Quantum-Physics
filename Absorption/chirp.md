# 30H · The same arrival after an unknown trip

[Research record](README.md) · [Prior work and predeclared comparison](chirp-protocol.md) · [Proof](chirp-proof.md)

The previous [three-level receiver](roll.md) knew the incoming phase profile. Now put a piece of dispersive glass in the path. It gives different colors different phase shifts. Neither the clock nor the receiver is told the amount. Can a single fixed receiver still identify the time of arrival, if it may sometimes say nothing?

**Requiring no mistakes at every possible setting changes the answer.** Even an arbitrarily short interval of possible quadratic dispersion rules out a nonzero error-free reading from any clock with only discrete initial energies. A clock whose energy has a continuous density can give some definite answers. Both statements assume a closed reader, one incident excitation and the same two possible time shifts as before.

## Which information survives on the surface?

Take two offsets from the central color of energy 6. One is .25 below and the other .25 above. Both receive the same additional phase because the distortion depends on the square of that offset. At the later arrival their relative phase changes by half a turn. This is an excellent pair for comparing arrival times.

| Contributions that can interfere | Signal energy | Clock energy | Total |
|---|---:|---:|---:|
| Lower color | 5.75 | .625 | 6.375 |
| Higher color | 6.25 | .125 | 6.375 |

The two energies in each row have to add to the same total. A discrete clock can arrange the pictured coincidence at a particular total. That one value has zero probability in a continuous pulse. The clock would need to supply reflected pairs for a whole range of totals. An ordinary density of clock energies allows that.

![Opposite frequency offsets receive the same quadratic phase. A mismatched reader makes mistakes.](chirp.png)

The green line is one construction. Its initial clock has a uniform coherent spread from 0 to .75. It gives **11.03% correct, no wrong reports and 88.97% blanks**, at every quadratic setting. This is an achievable rate. The apparatus also has unresolved memory for the absolute frequency offset. The curve does not establish the best possible rate or a minimal apparatus.

The familiar blue and orange bars come from leaving the three-level reader calibrated to zero dispersion. Even at a small coefficient of .003 it retains 65.9987% correct but makes about one error in 18 million launches. A tiny chance of error and an exact guarantee are very different specifications. If the coefficient is told to the reader, it can remove the phase and recover the [earlier optimum](roll.md).

An odd phase, such as an unknown cubic term, breaks the mirror symmetry. The same construction makes mistakes. Under the exact interval guarantee, **every initial clock** must fall silent for the cubic family in this model. The statement assumes the only auxiliary information is independent of the phase and the time label.

## A finite test with wrong reports included

Choose the earlier or later pulse independently with equal probability. Let a separate calibrated modulator set the quadratic phase coefficient to the sum of two independent uniform draws from −128 to 128. Keep that key away from the reader. Energies are in units $B=2\pi\hbar/\tau$ and y is the signed offset in units of B. The phase in radians is $\beta y^2$. The channel before absorption changes spectral phase only. Require gain $5B$ at one meter, the other unchanged, and vacuum in the signal. Give +1 for a correct valid label, −1 for a wrong valid label, and zero for anything else. Keep blanks, residual light, invalid gains and multiple reports.

Any stationary device whose initial reference energies are confined to **0, .375 and .75** has mean score at most .04894 under this randomization, even allowing mistakes. The mirror construction scores .11026. A sum of **1,280 or more over 16,000 independent trials** challenges this particular three-site restriction. For .005 adverse mean bias the conservative size is .00436 and power at least .9940. [Bounds and sample calculations](chirp-cost.csv). Only this comparison was predeclared.

Independently characterize the spectrum, relative delay, modulator's phase law, pump leakage, clock populations and coherence, vacuum checks, detector energy response and reset. Coefficient leakage, imperfectly mirrored frequencies and uncontrolled odd terms are major risks. Include spectral and phasing errors in the score budget or withdraw the test. A histogram of modulator settings alone cannot certify isolation.

**What the test cannot say.** A [five-level numerical example](chirp-sites.csv) already reaches a score of .09959 when mistakes are allowed. The proposed rejection does not establish a continuous apparatus, prove the cancellation mechanism, or distinguish the result from standard quantum mechanics. Classical interferometers also cancel even dispersion. The useful improvement is identifying which phase comparisons survive, and which reference states make those comparisons accessible.
