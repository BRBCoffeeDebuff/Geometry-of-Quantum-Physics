# 38P · The shortest list of resonant probes for a finite input

[Reader](stopping.md) · [Adaptive limit](stopping-proof.md) · [Prior work](stopping-protocol.md) · [Checks](stopping-check.md)

## What is optimized

A single lossless cavity mode successively interacts with fresh ground-state two-level atoms on resonance. Use the rotating-wave exchange
$$
H_I(t)/\hbar=g(t)(a\sigma_++a^\dagger\sigma_-),\qquad \theta=\int g(t)\,dt
$$
with a fixed coupling phase during each shot. Here $g$ has units of inverse time. Immediately read the atom's energy and stop at the first excitation. No other field operation, detuning or coherent reuse of a measured atom. Require a finite blank declaration with zero errors on the span of $|0\rangle,\dots,|K\rangle$. Optimize the number of atoms and the sum of absolute areas on the all-ground branch. In particular, this is a worst-case budget, without counting preparation, readout or reset.

On a coherent displacement $a\mapsto a+m/2$ the additional drive in frequency units is $mg(t)\sigma_x/2$, with spectral width per unit $m$ equal to $|g(t)|$. Thus $\int|g|dt\ge|\theta|$ is the [earlier resource](stopping-proof.md), attained for constant sign. This is an interaction budget, independent of the energy transferred.

## Dynamics and exact count

The conserved excitation is $a^\dagger a+\sigma_+\sigma_-$. For $n>0$ the incident state $|n,g\rangle$ rotates into
$$
\cos(\theta\sqrt n)|n,g\rangle-i\sin(\theta\sqrt n)|n-1,e\rangle.
$$
Vacuum is stationary. Thus a ground result leaves each number unchanged with a multiplicative amplitude. The no-hit effect is diagonal with entries
$$
b_n=\prod_j\cos^2(\theta_j\sqrt n).
$$
Cross terms cannot alter its probability. A hit reduces the number by one on each occupied input component. The field after the hit can depend on the hit time. This implements a vacuum test on the cutoff space and need not preserve the nonempty state. At resonance the atom gains $\hbar\omega$ and the field loses $\hbar\omega$ on a number input with a hit. The assumed spectrum, conservation and ideal energy projection supply that step. For coherent inputs the conditional mean field energy also reflects selection of the subensemble. The unconditional energy balance follows from the conserved excitation. No assertion about the cost of creating or reading the atoms follows.

Define $\mathcal S_K$ as the integers from 1 to $K$ divisible by no square of an odd prime. All powers of two are allowed. Each $n$ has a unique representation $n=s u^2$ with $u$ odd and $s\in\mathcal S_K$, by removing the maximum odd square. Then the simultaneous minima are
$$
N_K=|\mathcal S_K|,\qquad W_K=\frac\pi2\sum_{s\in\mathcal S_K}s^{-1/2}.
$$

**Sufficiency.** Use $\theta_s=\pi/(2\sqrt s)$ for each such $s$ once, in any order. For $n=su^2$ the cosine vanishes at $\pi u/2$. For $K=16$ only the separate pulse for 9 is redundant. For 25, the pulses for 9, 18 and 25 are redundant.

**Necessity.** For every required $s$ one pulse must kill its cosine exactly. That needs $|\theta|\ge\pi/(2\sqrt s)$. A pulse killing both $s$ and $t$ would make $s/t$ a ratio of odd squares. Their powers of two must then be identical and their exponents of all odd primes, each zero or one, identical by parity. Thus $s=t$. This proves both minima. Adaptive energy readout leaves only one history before the first hit. Random schedules cannot lower either exact minimum, since the nonnegative miss probabilities on a finite set must all vanish almost surely.

## Size and stopping

By inclusion-exclusion using the Möbius function,
$$
N_K=\sum_{\substack{d\le\sqrt K\\ d\ \mathrm{odd}}}\mu(d)\lfloor K/d^2\rfloor
=\frac8{\pi^2}K+O(\sqrt K).
$$
Indeed the floor and tail errors are each $O(\sqrt K)$ and the density is $\prod_{p\ {\rm odd\ prime}}(1-p^{-2})=1/[(1-1/4)\zeta(2)]$. Partial summation yields $W_K=(8/\pi)\sqrt K+O(\log(2K))$. A maximum coupling $g_{\max}$ bounds interaction time below by $W_K/g_{\max}$. A finite readout time per atom adds its own cost.

For coherent mean occupation $\lambda$, the blank probability after the list is $e^{-\lambda}\sum_{n\ge0}\lambda^n b_n/n!$. The excess over $e^{-\lambda}$ is at most the Poisson tail above $K$. It is strictly positive for $\lambda>0$ since some power of two above $K$ is untouched by any exact zero. A cutoff promise, a bound on the mean and a hard physical stop give different guarantees.

Continue the ordered list without a cutoff. Conditional on any finite $n>0$ the probability of no hit vanishes no later than its class representative. For a general number distribution $p_n$ the probability of no hit through probe $j$ is $\sum_n p_n b_n^{(j)}$ and the probability of first hit there is the drop from $j-1$ to $j$. Dominated convergence gives a probability $p_0$ of never terminating. For finite mean input number, on the nonempty sector the unnormalized expected number of interactions is bounded by $\sum n p_n$ since the decisive pulse occurs by probe $n$. Any $p_0>0$ still gives infinite unconditional mean duration for bounded coupling in the infinite ordered list. A finite cutoff always leaves a measured no-hit event, whose interpretation depends on the input promise.
