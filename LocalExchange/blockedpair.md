# 66O · A blocked crossing changes even the blanks

[Index](README.md) · [Prior work and test design](blockedpair-protocol.md) · [Program](blockedpair.py) · [Data](blockedpair-data.csv) · [Checks](blockedpair-check.csv) · [Steps](blockedpair-steps.csv) · [Short times](blockedpair-short.csv) · [Trials](blockedpair-trials.csv) · [Replay](README.md#replay)

Two receivers can both report just **blank** or **lit**. One lets everything through and only then simplifies its answer. The other physically blocks the next crossing while occupied. The second device changes which waves can come back. Even its chance of saying *blank* changes.

Start at the junction. At the specified time the chance of two blanks with a fresh receiver each time is **29.2034%**. Send the pair together into the one-step receiver and **32.5519%** end blank. Look earlier, at hopping time .8, and the two numbers are about 36.66% and 33.61% respectively. A rule that saturation always raises the chance of a blank fails. A blank at the read time is compatible with an earlier crossing.

![Simultaneous and separate launches for two preparations](blockedpair.png)

## What changed

Use [66N](tallmark.md) with its unit material shift up to capacity one. The comparison uses a new pulse and finite time. At time zero put both photons at site 0 in the same mode, receiver ready. Count the material state at the turn. Use two independent applications of the one-photon protocol for the control. The linear ladder with just its final indication reduced to blank or lit gives exactly this control's blank probability by factorization. There is no claim here about a stable mark, an incoming scattering eigenstate or the spectrum of [66M](sidepair.md).

## Why the sign starts negative

In the conserved sector remove the energy $n(d+1/2)$ and measure time by $s=2\pi Jt$. Here $d=2.25$, $J=.25$, $t$ counts ticks and energies before rescaling are in $2\pi A/\tau$ for tick duration $\tau$ and action scale $A$. The dimensionless one-body matrix $B$ has chain hopping $-1$, side couplings $.1$ at site zero and side energies $.444,1.244$. Its absolute row sums are at most 2.2. The two-body matrix in ordered coordinates is

$$
K=B\otimes I+I\otimes B .
$$

A symmetric initial vector stays symmetric. The bit replaces $K$ by $PKP$ on the range of $P$, deleting configurations where **both** coordinates are strictly right. Side sites count as left. The blank projector requires **both** left. It is smaller than $P$.

From $(0,0)$ the first forbidden point is $(1,1)$. Two paths reach it in two steps and two paths take it back to the only possible blank in two further steps, $(0,0)$. No other blank amplitude can differ through order four. Thus projection removes $4s^4/4!$ from the return amplitude, which interferes with the starting amplitude 1. Probabilities are even by reality of the matrix and initial vector. With $b_n$ the bit blank for $n$ photons,

$$
b_2(s)-b_1(s)^2=-s^4/3+O(s^6).
$$

Neither side shifts nor side couplings enter those shortest walks. The coefficient tests tend to $-.33322$ at the smallest step. Deleting no points restores zero difference for all times. Later walks need not have the same sign.

## Infinite chain check

At $s=3/2$, multiply the one-body entries by 250 to make them integers. Enumerate all walks of length at most $D$ from the starting point, combining integers at equal endpoints. Accumulate real and imaginary terms of the exponential with denominator $500^D D!$. This uses exact finite support of each power, without imposing an end wall. The self-adjoint integral Taylor remainder in vector norm is bounded by

$$
e_n=(3.3n)^{D+1}/(D+1)! .
$$

Indeed the generator norm is at most $2.2n$ even after compression and the propagator in the integral has norm one. The probability error is at most $e_n(2+e_n)$. At degree 44 the pair error is below $1.27\,10^{-19}$ before decimal conversion. For the reset square propagate the one-particle probability interval through squaring. The difference is $+.03348508464$ to shown precision.

Independent sparse exponentials agree within $10^{-9}$ at radius 48. Radius 2 misses the pair probability by .01162. The right panel starts both particles in the same packet with amplitudes $(1,i,-1,-i)/2$ at sites $-7$ through $-4$. The panels are finite-box diagnostics. Only the specified time and localized preparation use the infinite-chain certificate.

## Instrument and limits

Randomize independent blocks and read the material level destructively at the same elapsed time for each launch. A pair block scores one for a confirmed blank. A reset block needs two confirmed blanks. Count everything else as zero, retaining faults in the audit. Calibrate preparation overlap, pulse number, reset failure, readout and clock error separately. If their combined adverse bias on the difference is at most .005, the registered .018 cutoff has false rejection at most $2e^{-16.9}$ under equal means and miss risk at most $\exp[-10^5(.03348508-.023)^2]$ under this bit model by Hoeffding. The seeded 100,000 blocks per arm give .32719 against .29104. These are synthetic. A null at this precision challenges the chosen link and timing. Other interactions or incomplete resets can give differences too.

The calculation explains why a readout shortcut fails. It uses ordinary quantum evolution, assumes a capacity and requires calibrated pair preparation. The early negative sign motivates testing a broader class of fluctuating efficiencies with coherent pulses.
