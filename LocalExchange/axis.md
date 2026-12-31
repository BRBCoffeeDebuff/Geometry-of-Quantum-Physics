# 62V · How to find a tilted interaction from local readings

[Index](README.md) · [Prior work and test design](axis-protocol.md) · [Program](axis.py) · [Data](axis-data.csv) · [Input columns](axis-inputs.csv) · [Refinement](axis-tests.csv) · [Alias](axis-alias.csv) · [Replay](README.md#replay)

Imagine tracking the tip of a rotating arrow. An unknown interaction can push its shadow in one fixed direction. To measure the underlying turn we can combine experiments so that their expected turning contributions cancel. Any remaining change shows which way the interaction pushes. Read at right angles to that direction to measure the turn itself.

The method gives two possible frequencies at one observation length, 1.25 and 1.46485, in the example. With exact averages at two lengths it recovers 1.25 and the interaction angle 0.4 radian. **The planned finite precision still admits the second frequency.** This distinction between mathematical identification and experimental resolution rules out treating an exact fit as a successful design by itself.

![Two durations isolate a single exact zero of the rank error, while the finite precision allowance still admits other gaps](axis.png)

## The measured matrix

Keep [62U](slope.md) with the contact term $C(t)\otimes(n_x X+n_yY)$, where the real unit vector $n$ is unknown but common to all probes. Use $r=(\langle X\rangle,\langle Y\rangle)^T$ and the clockwise quarter turn $J(x,y)=(y,-x)$ in this section. For each probe $j$ form two columns from single readings on fresh preparations,
$$
D_j=r_j(T_j)-r_j(0),\qquad A_j=J\int_0^{T_j}r_j(s)\,ds .
$$
The integral is the interval length times the uniform-time mean. The commutators give
$$
D=\omega A+Jn\,b^T,\qquad b_j=2\int_0^{T_j}\langle C(s)\otimes Z\rangle_j\,ds .
$$
Only $D$ and $A$ are measured. Changes in the background or contact strength are allowed. The direction must be shared. Its sign is inseparable from that of $C$.

Suppose the two rows of $A$ are independent. Set $P=I-A^+A$, the projector onto the null space of $A$, with $A^+$ its Moore–Penrose inverse. If $DP\ne0$ we have the following test.

1. $DP=Jn\,b^TP$ must have rank one. The left null direction gives $n$ up to sign.
2. Then $n^TD=\omega n^TA$ and $n^TA\ne0$. The unique candidate is the dot product of these two rows divided by $\|n^TA\|^2$. Check the full row equation. A component left over rejects the assumed form.
3. Conversely those tests give a factorization with some real nuisance row $b^T$ because both residual rows point along the same output direction in the two-dimensional plane. They need not prove that a particular microscopic bath realizes that row.

In the special case $DP=0$, examine $D-\nu A$ directly. One needs rank at most one for any candidate $\nu$. For two independent columns this simply makes $\nu$ a real eigenvalue of $DA^{-1}$. Two algebraic solutions need not be two physically realizable environments. With no interaction $D=\omega A$ and rank-two $A$ still determines $\omega$ while the contact angle disappears.

## Failure cases

* For the first two [measured columns](axis-inputs.csv) at length $2/3$ in the 36-site example, the two eigenvalues above both pass the rank test. Adding two columns at $4/3$ gives the nonzero singular value 1.11069 of $DP$. The remaining singular value is below $10^{-14}$. The angle and gap recovered from those four pass a held-out equatorial input at angle 0.8 after one time unit.
* A **physical alias** occurs already on one spin. Take $H/\hbar=k(\sqrt3 X/4+B/2)$ for $k=1,2$. Over $2\pi$ the Bloch vector makes $k$ full turns about the same axis. The change vanishes, and averaging projects onto that axis. For positive $X$ and $Y$ inputs the integrated transverse components agree in the [two devices](axis-alias.csv), with different gaps 0.5 and 1. This case has rank-one $A$. Sampling time-resolved data or changing the window could distinguish them.
* Changing the axis from 0.4 to 1.3 at the second duration spoils the common-direction description. Simple agreement with a separate choice of direction for each duration is insufficient.

## What the data could exclude

For each setting take independent signed measurements for the initial pair, final pair and two uniform-time means. With 200,000 measurements per mean for five settings, all 30 sampling errors are bounded by 0.010 except with probability at most $60e^{-10}$. Include 0.002 combined systematic bias per mean, with timing uncertainty converted into that budget. For a common candidate $\nu$ reject it only if the smaller singular value of the measured residual exceeds
$$
\epsilon(\nu)=\sqrt{2\sum_j(0.024+0.012\,|\nu|T_j)^2}.
$$
The bound follows by bounding every entry error and then the Frobenius norm. It holds simultaneously across the frequency scan. No uncertainty from fitting an angle is ignored because the singular value minimizes over all left directions.

For the four primary columns at the ideal means, the spurious frequency gives 0.09064 against allowance 0.11876, too small to exclude. The scan in steps of 0.0025 admits frequencies from about 1.048 to 1.55 on that grid. For the deliberately changing axis the residual exceeds the allowance by more than 0.41 over the entire interval $[0,2]$. The code covers gaps between grid points by the sum of the spectral norm of $A$ and the Lipschitz bound $0.012\sqrt{2\sum T_j^2}$ times half a grid step. These are design values, not observations.

Run **python3 -B axis.py** here. [Refinements](axis-tests.csv) compare analytic integration of the spectral phase differences with Gauss–Legendre quadrature and increasing line lengths. The ordinary Hamiltonian propagated the states without estimating the interaction from the target equation. Error is below $10^{-8}$ on the designated final cases. Calibrate transverse axes, state preparation, stability of the unknown direction, time randomization, missing trials and measurement drift. A failed rank test challenges only a common equatorial interaction model. Full quantum dynamics describes all of these examples.
