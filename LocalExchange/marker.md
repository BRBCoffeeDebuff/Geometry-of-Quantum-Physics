# 62K · A passing wave can set a local bit

[Index](README.md) · [Prior work and test design](marker-protocol.md) · [Program](marker.py) · [Data](marker-data.csv) · [Checks](marker-probes.csv) · [Refinement](marker-steps.csv) · [Replay](README.md#replay)

Put a two-state memory next to the link between sites 5 and 6. A wave crossing to the right rotates the memory from zero to one. A wave returning through the link undoes that rotation. Long after a pulse passes, the chance of finding it near the memory falls toward zero while the chance of reading one rises toward certainty. A nearby reflecting wall can spoil the result.

This is a one-gate example of the [Feynman computer](marker-protocol.md). It answers a narrow physical question. A local memory can retain a mark even after a wave has left the neighborhood. It also tells us precisely what the model had to provide in advance.

![The memory remains set as the nearby sites empty, and the short chain allows the wave to return](marker.png)

## A change of basis solves the dynamics

Take a half-line $n=0,1,\ldots$ with real hopping $J>0$ between neighbors. In this chapter $J$ denotes hopping energy, distinct from the quarter-turn operation elsewhere. Add a memory with two equal bare energies and initial state $|0\rangle$. On the forward link from $m-1$ to $m$ replace $J I$ by $J U$, for any unitary $U$ on the memory. On the backward link use $J U^\dagger$. If $H_0$ is the ordinary line Hamiltonian, define
$$
W=\sum_{n<m}|n\rangle\langle n|\otimes I+
\sum_{n\ge m}|n\rangle\langle n|\otimes U .
$$
The fixed Hamiltonian is exactly $W(H_0\otimes I)W^\dagger$ by multiplying neighboring factors. There is no time switch. Start at the endpoint with $m\ge1$. At dimensionless time $t=Jt_{\rm lab}/\hbar$, the amplitude at $n$ equals
$$
a_n(t)=(-i)^n[J_n(2t)+J_{n+2}(2t)]
$$
from [62F](spectrum.md), multiplied by $|0\rangle$ to the left or $U|0\rangle$ to the right. Here $J_n$ is a Bessel function. Tracing out the line gives a mixture of the two memory states with right weight
$$
F_m(t)=1-\sum_{n=0}^{m-1}|a_n(t)|^2\longrightarrow 1 .
$$
Each fixed-site amplitude vanishes. No monotonicity is required. For a real rotation through $\theta$ the probability of a one is $F_m(t)\sin^2\theta$. A zero rotation leaves the entire propagation intact and produces no mark. Hence propagation and even its exact time distribution cannot force the record. A gate, a ready state, a reference basis and a readable degree of freedom are inputs.

**Why [62J](release.md) still holds.** The memory is situated at one link, but the reading $I_{\rm line}\otimes|1\rangle\langle1|$ sums over infinitely many possible positions of the departing wave. Its range is infinite-dimensional. A probe requiring the wave to be at site 6 has finite rank and loses its signal.

## Does the bit select an outcome?

For an input label in $\alpha|0\rangle+\beta|1\rangle$ use the controlled rotation that acts only on label one, with $\theta=\pi/2$. In the right portion the state of label and memory is $\alpha|00\rangle+\beta|11\rangle$. The probability of a one is $F_m|\beta|^2$ by the usual measurement rule. For an equal positive superposition the input alone passes its initial superposition test with probability $1-F_m/2$. The entanglement is recoverable. On a finite line, evolve backward before any measurement and the joint initial state returns exactly. Changing the sign of the Hamiltonian would itself be a control. The closed dynamics accounts for a correlation, with no rule picking one of the two alternatives. Nor does convergence of one-time readings prove that a monitored trajectory never changes its answer.

## Finite check

At time 20 the flip gives 0.998439 against 0.001641 on the adjacent sites. With no gate the mark probability is zero. With a half rotation or an equal controlled input it is 0.499219. The latter gives 0.500781 in the superposition test and a reversal probability of one before readout. On 12 sites the mark gives 0.703799. The [eight comparisons](marker-probes.csv) use 192 sites for the long line. The [refinement](marker-steps.csv) compares sparse matrix propagation in the full product basis to Bessel functions. Maximum long-line error is below $2\times10^{-14}$ for 96 and 192 sites. Run **python3 -B marker.py** here. No sampling or random seed enters the calculation.

A programmable hopping array with internal states can test the eight populations on fresh launches. Resolve the memory separately from occupancy of sites 5 and 6. Calibrate the link unitary in both directions, time, stray reflection, efficiency and readout errors. Keep losses as discrepancies unless independently covered by the 0.01 bias budget. With 5,000 independent binary trials per setting the simultaneous sampling failure bound at 0.04 is $16e^{-16}$. Reject the calibrated finite model if any difference exceeds 0.05. A wave array using separate rails for memory states reproduces the amplitudes, though a split into rails alone would not demonstrate a physically separate local memory.

The gate assumed equal memory energies. Nothing yet explains payment of a fixed nonzero amount.
