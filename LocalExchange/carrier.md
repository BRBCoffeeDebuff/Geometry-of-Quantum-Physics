# 60H · One pitch still allows a fork

[Index](README.md) · [Prior work and test design](carrier-protocol.md) · [Program](carrier.py) · [Data](carrier-data.csv) · [Controls](carrier-tests.csv) · [Replay](README.md#replay)

A spectrometer sees a single pitch. A control dial changes the contact strength, another changes its phase. Even scanning these controls fails to distinguish the two fast receivers by their average readings. Resolve two hidden states separately and the curves part company.

![The common controls preserve equality and a level-selective change breaks it](carrier.png)

**What might actually be energy?** Ordinary quantum mechanics identifies a free system's energy with $\hbar$ times its generator of time translations, up to a zero point. Then one sharp change of angular frequency already specifies one sharp energy change. To ask whether that identification follows from resonance, call the independently conserved reading $Q$ a meter quantity. It may simply be a different conserved charge. This example tests the inference from resonance to energy. It cannot contradict the ordinary identification in a device known to measure energy.

## Same clock, different amount

Give each side five orthogonal states labeled by

$$
q=(0,1,5/4,13/8,2),\qquad k=(0,1,2,2,2).
$$

In their respective bases the receiver meter is $\Delta q$ and the source meter is $\Delta(2-q)$. Their free time generators are $\omega k$ and $\omega(2-k)$ with $\omega>0$ in radians per second. These labels can be calibrated on each side separately. In particular a transition probe from state 0 to 1 measures the same line in both devices. The joint launch is a clock eigenstate. It has no oscillating one-point mean by itself.

Write $|j\rangle$ for both labels equal to $j$, beginning at $j=0$. On these matched states let

$$
F=(|1\rangle\langle0|+|b\rangle\langle1|)/\sqrt2,\qquad
b=|3\rangle\quad\text{or}\quad b=(|2\rangle+|4\rangle)/\sqrt2 .
$$

Extend by zero in the full 25-dimensional product. Both conserve the meter sum, and $[K_S,F]=-\omega F$, $[K_R,F]=\omega F$. Thus a **single** frequency is exchanged on every forward matrix element. Each meter jump is at most $\Delta$. The autonomous generator adds $\Omega(F+F^\dagger)$ to the free generator. In time units $\Omega^{-1}$ the occupied interaction width is 2 and complete transfer past the first step occurs at $\pi$, the [earliest possible time](fastest.md). The meter reads $13\Delta/8$ for the line and either $5\Delta/4$ or $2\Delta$ for the fork.

## Stronger comparison with controls

On the accessible triple $(|0\rangle,|1\rangle,b)$ the matrices of $F,F^\dagger,k_R,k_S$ are identical for both devices. So are the compressions of both meter observables. Replacing the contact by $g(t)F+\overline{g(t)}F^\dagger$ and adding any real detuning times $k_R$ gives identical reduced evolution for piecewise continuous controls. Consequently all time overlaps, clock populations, phase responses and meter means from this launch agree for every such schedule. This includes response to comparisons across different input schedules. The externally controlled protocols are diagnostic. The shortest-time claim uses the original constant contact.

Compression does not preserve squares. If the last direction has probability $p_b$, the variance difference is $9p_b\Delta^2/64$. The hidden states are degenerate in clock frequency. A probe shifting the receiver levels 2 and 4 in opposite directions breaks the reduction. Neither a meter-resolved measurement nor arbitrary local tomography was part of the equivalence. Without degeneracy a fixed final clock label would fix a stationary meter reading for a projective meter on that space. Different steps of the same pitch could still have different increments.

## Checks and a measurement

[Tests](carrier-tests.csv) compare the full driven product with an independent three-state equation by DOP853 and RK45 plus direct exponentials for constant cases. The largest reduction discrepancy for permitted probes was below $1.7\,10^{-11}$ at 97 times, including a change of carrier from 5 to 7.7. The free carrier is removed analytically after checking the commutators. The coarse and refined DOP853 runs differ by less than $7\,10^{-6}$. No random draws enter.

**Failed control retained.** A differential shift of $\pm0.45\Omega$ gives a peak mean difference of 0.02152 steps or less. It missed the 0.05 contrast used in the first implementation. A subsequent exploratory choice of $\pm\Omega$ gives a final difference of 0.17426 steps. This second choice was made after inspecting the first result. It would need fresh testing.

For a primary prospective test keep the carrier unsplit. Count every launch, read the source loss and receiver gain jointly, and use [the fixed 40-launch bin test](fork.md#what-to-measure) with its independent 5% total error allowance. Verify the single line by phase-sensitive spectroscopy on the accessible transitions, and keep the calorimeter calibration independent of those frequencies. The ordinary quantum prediction for a genuinely energy-calibrated receiver conditional on two clock steps is $2\hbar\omega$. Agreement of a separate meter with that energy is itself an extra physical fact. Classical coupled modes reproduce the controlled intensities. Their conversion into a unique stochastic reading needs a further model.
