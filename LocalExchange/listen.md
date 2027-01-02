# 62R · One dark port compares two other contacts

[Index](README.md) · [Prior work and test design](listen-protocol.md) · [Program](listen.py) · [Data](listen-data.csv) · [Resolvent checks](listen-tests.csv) · [Refinement](listen-steps.csv) · [Delay scan](listen-series.csv) · [Replay](README.md#replay)

Prepare the state that should miss the first trine exit. Read only that exit after a randomly chosen wait. **It compares the other two exits.** If they have the same energy distribution at their contacts the first one stays dark, whatever its own spectrum. If the two distributions differ, its average reading is positive under the ideal delay law. The size of the reading depends on the sensitivity of the first arm.

The distinction is practical. A three-way junction with a changed second arm gave a predicted first-port rate of **4.82%** in this protocol. Changing only the first arm gave zero. Making the first arm expensive enough reduced the same mismatch signal to about one part per million. A small measured rate can be inconclusive.

![The same two arms give very different signals when the monitor changes. A weighted spectral difference gives the integrated rate](listen.png)

## Why just one input works

Use [62Q](unlit.md) with rank-one equatorial trine rows $k_i$ of squared norm $2/3$, $E_i=k_i^\dagger k_i$, zero source energy, separate self-adjoint arms $B_i$ and unit contact vectors $e_i$. Energies are in common coupling units and times in $\hbar$ divided by that energy. Prepare a unit vector $\psi$ perpendicular to the first direction. Write $q_1(t)$ for the probability of being anywhere in arm one. For $z=x+iy$, $y>0$, put
$$
m_i=\langle e_i,(z-B_i)^{-1}e_i\rangle,\quad M=\sum_i m_i E_i,\quad
D(z)=\det(zI-M),\quad h_1^2=-\frac{\operatorname{Im}m_1}{y}.
$$
Here $h_1=\|(z-B_1)^{-1}e_1\|$ and $D$ is a determinant, separate from earlier symbols for energy gaps. The functions $m_i$ encode energy distributions broadened to resolution $y$ through the Cauchy kernel.

Eliminate the arms. The arm-one part of the resolvent on the prepared state is
$$
(z-B_1)^{-1}e_1\, k_1(zI-M)^{-1}\psi .
$$
For a two-dimensional source, $\operatorname{adj}(zI-M)=(z-\operatorname{tr}M)I+M$. The first term dies against $k_1\psi=0$. Also $k_1 E_1\psi=0$ and $k_1(E_2+E_3)\psi=0$. Hence the numerator reduces to $(m_2-m_3)k_1E_2\psi$ and [62Q](unlit.md) gives $|k_1E_2\psi|^2=1/18$. Direct expansion gives $D=z^2-2z\sum_i m_i/3+\sum_{i<j}m_i m_j/3$.

Now choose the delay with exponential density $2y e^{-2yt}$ and take just one population reading per launch. By the [standard Parseval identity for propagation](listen-protocol.md), applied to the arm-valued signal multiplied by $e^{-yt}$ on positive times,
$$
\boxed{Q_y=\int_0^\infty 2y e^{-2yt}q_1(t)\,dt
=\frac{y}{18\pi}\int_{\mathbb R}
\frac{h_1^2}{|D(x+iy)|^2}\,|m_2-m_3|^2\,dx.}
$$
The weight is strictly positive at every finite $x$. The contact vector is nonzero, and $zI-M$ has positive definite imaginary part. At any one $y>0$, zero average forces equality of the continuous functions on that horizontal line, hence equality throughout the upper half-plane by analyticity, and equality of the contact measures by inversion. Conversely equal measures give zero. Since $q_1(t)$ is continuous and nonnegative, zero average also implies darkness at all times. No continuum or decay assumption is required. This strengthens the trine part of 62Q from three all-time conditions to one pair comparison per randomized setting.

## What a finite reading constrains

Give every sampled delay beyond $T$ score zero. The mean $Q_{y,T}$ per launch then satisfies
$$
Q_{y,T}\le Q_y\le Q_{y,T}+e^{-2yT}.
$$
Thus the instrument bounds the weighted spectral integral, without resolving energies. A known positive lower bound $b$ on $h_1^2/|D|^2$ over an energy interval $I$ also yields
$$
\int_I|m_2-m_3|^2\,dx\le\frac{18\pi}{yb}\big(Q_{y,T}+e^{-2yT}\big).
$$
For example $|m_i|\le1/y$ and the contact isometry gives $\|M\|\le1/y$. If the first contact's spectral measure is supported in $[-L,L]$ and $|x|\le R$, one may use
$$
b=\frac{1}{((R+L)^2+y^2)(\sqrt{R^2+y^2}+1/y)^4}.
$$
This conservative bound can be very weak. No finite-accuracy conclusion of equality or unique reconstruction follows.

**Failure of uniform sensitivity.** Raise only the monitored line's spectrum to $[d-2,d+2]$ with $d>2$. For the unit input $\|H\psi_t\|=1$ since the source energy vanishes and the combined coupling is isometric. The first arm equation gives $(d-2)\|Y_1(t)\psi\|\le1+\|k_1\|\le2$. Thus $q_1(t)\le4/(d-2)^2$ for all times while the other two arms remain unchanged. This is a counterexample to estimating an unweighted discrepancy without calibrating the monitor.

## Test numbers

Use unit hopping, $y=1/16$, mean delay 8 and $T=80$. Omitted mass is 0.0000454. For equal half-line leads shifted by the indicated costs the predictions are

| Costs in order | Capped average | Fixed time 20 |
|---|---:|---:|
| 0.5, 0.5, 0.5 | 0 | 0 |
| 0.5, 1.5, 0.5 | 0.048191 | 0.091859 |
| 1.5, 0.5, 0.5 | 0 | 0 |
| 10, 1.5, 0.5 | 0.000124 | 0.000034 |
| 100, 1.5, 0.5 | 0.0000011 | 0.00000018 |

For these known mismatches a fixed time of 20 gives the larger primary signal. The randomized test buys a precise comparison across energies, with no single chosen instant at which a recurrence can hide a difference.

Run **python3 -B listen.py** here. For each semi-infinite line the contact resolvent solves $m=1/(z-d-m)$ with $m\sim1/z$. Quadrature of the right side gives 0.0481954003 in the primary unequal case. A [separate finite graph](listen-steps.csv) integrates exact eigenmode phase differences up to the cap. Refining the wall from 16 to 256 sites separates reflections from time truncation. Tightening the quadrature tolerances changes that integral by less than $5\times10^{-11}$. Small negative values around $10^{-17}$ at an exact zero are roundoff. [Complex random arm tests](listen-tests.csv) at seed 621233 include invisible extra modes. The maximum squared resolvent-norm discrepancy was below $5\times10^{-16}$. [Other delay widths](listen-series.csv) were exploratory.

Use only the first three settings for a prospective test. Calibrate trine angles, timing distribution, efficiencies, first-arm sensitivity, cross-coupling and background independently. Use 30,000 fresh trials at each setting, keeping all delays and losses. With absolute bias at most 0.004 per mean, simultaneous half-width 0.019 fails with probability at most $6e^{-13.5}$ by Hoeffding and a union bound. Add the omitted mass to the upper endpoint for uncapped comparisons. Reject an ideal matched pair only when the corresponding lower endpoint exceeds zero. Reject a calibrated finite rate if outside the interval with numerical errors included. The arms, input and population readout must all meet the assumptions. This is an internal test of a linear wave apparatus shared with standard quantum dynamics.
