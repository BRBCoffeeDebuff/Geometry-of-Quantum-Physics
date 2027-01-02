# 86G · The price of favoring one direction

[Index](README.md) · [Prior work and test design](switchends-protocol.md) · [Program](switchends.py) · [Data](switchends-data.csv) · [Additional devices](switchends-trials.csv) · [Replay](README.md#replay)

A device can strongly favor one direction. If we send the pulse the other way, **the average of the two arrival fractions cannot beat the best real device** for the same clock, direct coupling and bandwidth. This holds even when neither transfer is described by real couplings.

In the benchmark, the average cannot exceed 39.02%. A verified forward fraction of at least 60% implies a reverse fraction below 18.04%. The example from [86D](weakdirect.md) actually gives 62.21% forward and 0.79% reverse. Reversing the bias on the device as well as swapping the ports would give 62.21% back and spoil the comparison.

![A joint ceiling on both directions and a three-mode device that favors one direction](switchends.png)

The straight line is a necessary bound. It does not describe the entire attainable region.

## A reduction to real waves

Let $H$ be fixed Hermitian, $u,v$ two orthogonal unit port directions, $|v^\dagger H u|\le d$ and $t$ the clock in half-bandwidth units. Assume the relevant spectrum lies in $[-1,1]$ for both directions. Write $F=|v^\dagger e^{-itH}u|^2$ and $B=|u^\dagger e^{-itH}v|^2$. Let $M(t,d)$ be the sharp [86E maximum](realarrival.md) for real couplings. Then

$$
\boxed{\ (F+B)/2\le M(t,d).\ }
$$

The bound is sharp since a real maximizing device has $F=B=M$. In fact this proof works for any allowed spectral set with the corresponding real maximum.

Diagonalize $H$ and rephase the eigenvectors to make $u$ real. In this basis write $v=r+i s$ and put $x=Hu$. Both $r$ and $s$ are orthogonal to $u$. The average is

$$
|r^T e^{-itH}u|^2+|s^T e^{-itH}u|^2
$$

since the interference terms cancel on reversing. To turn this into a mixture of admissible real experiments we must still meet the direct constraint in **each** term.

Set $k=|v^\dagger H u|$. Consider $L(w)=(w^Tx)^2-k^2\|w\|^2$. Then $L(r)+L(s)=0$. Changing the overall phase of $v$ rotates the pair by a real angle. A quarter turn interchanges the two values of $L$. Continuity gives a phase where both vanish. This is a rank-two case of the quadratic decomposition in the [method screen](switchends-protocol.md). Normalize each nonzero part. Both new real port directions have direct magnitude exactly $k$. The average is a convex combination of their probabilities with weights $\|r\|^2,\|s\|^2$, summing to one. Each is bounded by the real optimum. An orthogonal basis change gives ordinary real site ports for each experiment.

The same phase choice works at all times. The proof needs individual source and receiver directions. The [unresolved aggregate](widearrival.md) has a different operational reverse because several orthogonal launches may be required.

## Apparatus and independent checks

Use one pair of resolved modes and the same constant device in both directions. Calibrate angular width, direct strength and elapsed time independently. For optical powers normalize by the respective launch energy. Do not retune internal phase shifters or reverse a magnetic bias. Use fresh preparations to check for heating or memory. A direction difference is compatible with lossless unitary dynamics and ordinary coupled waves. It does not establish irreversibility.

At $t=\pi/2,d=0.35$ the numerical upper bound including grid allowance is less than 0.390161. At least 60% forward therefore gives $B\le0.180322$. For a prospective one-excitation test fix 1,000 launches in each direction with randomized order and independent errors. Require combined upward bias of the average at most 0.02 and independent clock and strength caps no greater than the benchmark. At 889 or more definite arrivals in 2,000 launches reject the whole fixed-device description under these calibrations. The one-sided Hoeffding bound is less than 1% even for different means in the two directions. No missing launches are discarded. This two-direction test and the earlier single-direction symmetry tests are alternative primary designs. Correct for multiple tests if combining them.

The program compares direct evolution, exponentials and the real decomposition, including a held-out clock and cap. A square with imaginary phase around the loop but no diagonal terms gives equal directional probabilities because amplitudes between opposite sublattices involve only odd powers of $H$. Thus equality cannot certify real couplers. In the three-mode example replacing $H$ by its complex conjugate during the swap gives a spurious violation. Transposition of the propagator explains why. The 512 deterministic seeded random checks through dimension 19, seed 8607, agree to $10^{-8}$. They sample possible devices, without experimental significance.

The loose reverse bound for the fastest example leaves a useful question. Would a different device attaining that same forward ceiling have to make the same reverse prediction?
