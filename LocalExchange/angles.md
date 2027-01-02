# 60D · All the distances can miss a phase loop

[Index](README.md) · [Prior work and test design](angles-protocol.md) · [Program](angles.py) · [Data](angles-data.csv) · [Controls](angles-tests.csv) · [Replay](README.md#replay)

Imagine making a map with the angle between every pair of wave states along a pulse's history. Two contacts below give the same map. Even a perfect meter of average energy and power cannot tell them apart. Only the first reaches its own limit. The clue is what happens around a triangle of three times. Carry a phase comparison all the way around and the two histories disagree.

![The overlap curves coincide, but only A meets its own mean ceiling](angles.png)

## A three-frequency example

Write $z=e^{-it}$, $a=0.8$, $b=1-a$, $r=ab$. Consider the two return amplitudes

$$
C_A=(a+bz)^2,\qquad C_B=(a+bz)(b+az).
$$

Their spectral probability vectors on angular frequencies $0,1,2$ are $(.64,.32,.04)$ and $(.16,.68,.16)$. Each pair of factors has equal modulus on the unit circle. Thus $|C_A(t-s)|=|C_B(t-s)|$ at **every** pair of times. This fixes all distances $\arccos|C|$ on the ray history. The polynomial factor reversal is [known](angles-protocol.md).

For each probability vector $w$ construct the three-dimensional tridiagonal generator by orthogonalizing $1,\omega,\omega^2$ in the weighted spectral space. Use the common physical energy list $0,1,1/(1-2r),2$ in units of the step. Assign the ordered chain to $0,1,2$ in A and $0,1,1/(1-2r)$ in B. Give the unused state zero generator frequency. The full generator spectra coincide. Both first edges attain the cap, both second edges respect it. As in [60B](reach.md), these are conserving exchanges at a single contact by pairing each energy with its source complement. The choice of active transitions differs.

For either contact $p_0=|C|^2$. The normalized last direction in the ordinary spectral coordinates is proportional to $(1/\sqrt{w_0},-2/\sqrt{w_1},1/\sqrt{w_2})$, orthogonal to the first two power vectors. Hence

$$
p_2=\frac{|1-z|^4}{1/w_0+4/w_1+1/w_2}.
$$

The multipliers of $|1-z|^4$ are $r^2$ and $r(1-2r)/2$. For end energy $q$, the mean is $1-p_0+(q-1)p_2$. The chosen $q$ makes that expression and its derivative identical. The geometric ceiling is $1-p_0+p_2$. At $\pi$ the physical probabilities are

| Contact | Empty | One | 25/17 | Two | Mean | Ceiling |
|---|---:|---:|---:|---:|---:|---:|
| A | .1296 | .4608 | 0 | .4096 | 1.28 | 1.28 |
| B | .1296 | 0 | .8704 | 0 | 1.28 | 1.7408 |

Thus every pairwise angle and the full power curve together miss a 0.4608-step shortfall. Holding the set of *active* final levels fixed would exclude this construction. With both final energies set to two even the means disagree by 0.4608 at $\pi$. When $a=b$, the two polynomials coincide and the example collapses.

## The missing information is measurable

For times $0,\pi/2,\pi$ the oriented overlap product around the triangle is $C(\pi/2)^2 C(\pi)^*$. Individual phase conventions and a constant frequency shift cancel. The imaginary part is $-0.13824$ for A and zero for B. This is a Bargmann invariant, accessible with a controlled cyclic permutation of three independent prepared copies and an ancilla phase readout. Fix orientation and sign by a separate three-state calibration. Interferometric classical mode overlaps give the same product.

With 4,000 independent triple preparations, a calibrated sign readout in $[-1,1]$ and total mean bias at most 0.01, classify below $-0.06912$ as A, above as B. The worst one-sided error is at most $\exp[-4000(0.06912-0.01)^2/2]<0.001$ for this pair. Count missing signs in the adverse direction and leave unresolved if the threshold lies in the resulting interval. A single triangle need not classify arbitrary contacts. Direct energy spectroscopy is easier if the measurement of interest is the receipt. Triangle interference isolates the lost geometric information.

[Controls](angles-tests.csv) use 129 times, all grid pairs, direct matrix exponentials and independent DOP853 integration. Tightening relative tolerance from $10^{-6}$ to $10^{-12}$ reduces the largest integration discrepancy from $1.45\,10^{-6}$ or less to below $1.6\,10^{-12}$. Two held-out factors and an overall frequency shift of 1.17 pass. These are deterministic checks. The conventional calculation is a three-component Fourier sum. The lesson for a shortest-distance explanation is specific. The metric restricted to the observed orbit omits a phase loop, even before a measurement rule is considered. The full complex geometry can include the loop. [60A](fork.md) still rules out a unique payment from complete overlaps and mean alone.
