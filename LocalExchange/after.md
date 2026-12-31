# 62T · A detector can reveal its gap while it stays connected

[Index](README.md) · [Prior work and test design](after-protocol.md) · [Program](after.py) · [Data](after-data.csv) · [Refinement](after-steps.csv) · [Resonant pair](after-pair.csv) · [Replay](README.md#replay)

Wait until the wave has gone by. Tip the memory into a superposition and see how far it turns in a fixed time. The switch stays connected throughout. If the wave stays far from the link, the bit turns almost as if it were free. A few readings on **other launches with no pulse** can certify this approximation.

For the [two indistinguishable lines](offset.md), a local pulse at time 20 followed by a delay of $\pi$ gives reference probabilities **0.999808 and 0.000163**. Ordinary propagation before the pulse is identical. These are predictions of the specified unitary model. The experiment deliberately changes a record in order to learn its energy scale.

![Precession separates the two gaps at late times, but reflections and trapping can invalidate the small-error guarantee](after.png)

## The comparison with a free bit

Keep the [62S Hamiltonian](offset.md) in hopping units. Let $\psi_t$ be the joint wave on the unpulsed trajectory, $p(t)$ the source probability and $h(t)$ the probability on sites zero **or** one. At time $t$ apply
$$
V=2^{-1/2}\begin{pmatrix}1&1\\-1&1\end{pmatrix}
$$
to the bit. This carries a set bit to the positive equal superposition. After lag $u$ compare the actual vector $e^{-iuH_d}V\psi_t$ with $V_u\psi_{t+u}$, where $V_s=e^{-idsB}V e^{idsB}$ is the rotation transported by the bare bit. All position-only terms commute with it. Differentiate $e^{-i(u-s)H_d}V_s\psi_{t+s}$ to get the residual $i[C\otimes X,V_s]$ inside the unitary. The crossing operator $C$ exchanges the two sites and vanishes elsewhere. Direct multiplication gives $\|[X,V_s]\|=\sqrt2|\cos(ds)|$. The norm error is at most
$$
\int_0^u\sqrt{2h(t+s)}\,|\cos(ds)|\,ds
\ \le\ L_d\sqrt{\bar h},\qquad
L_d=u\sqrt{1+\frac{\sin(2du)}{2du}},\quad
\bar h=\frac1u\int_0^u h(t+s)\,ds.
$$
Use the continuous value at $d=0$. This comparison needs the **unpulsed** contact probabilities only. We used Cauchy–Schwarz in time. All times are in units of $\hbar/J$.

In the comparison vector the portion away from the source has the bit along $(1,e^{-idu})/\sqrt2$ up to a common phase. At the source the bit is orthogonal to it. Project onto the wrong bit direction. Its comparison amplitude has norm $\sqrt{p(t+u)}$. The triangle inequality gives
$$
\boxed{p_{\rm wrong}\le\min\left\{1,\left(\sqrt{p(t+u)}+L_d\sqrt{\bar h}\right)^2\right\}.}
$$
At $u=\pi$ and gaps 0.25 and 1.25, the two right directions are orthogonal, so one reference test suffices. For the successful infinite line in [62L](step.md), the unpulsed probabilities on both sites vanish at late times. Thus for every fixed lag this becomes free-bit spectroscopy in the limit. A finite device need only satisfy the displayed finite bound during the probe.

**Failed shortcut.** On a resonant two-site system the unpulsed source is empty both at $t=\pi/2$ and at $t+u=3\pi/2$. The wave occupies the contact with probability one throughout. The [actual reference rates](after-pair.csv) are 0.86018 and 0.65228. Empty endpoints alone do not justify either free prediction. A 12-site reflector and a step of 1.5 likewise lose the useful guarantee for some delays.

## Test and uncertainty

Run **python3 -B after.py** here. The primary 160-site calculation gives end probability 0.00012271 and average two-site occupancy 0.00040958. The two error bounds are 0.00854 and 0.00618. The [refinement log](after-steps.csv) compares a direct spin exponential with a pair of scalar tridiagonal evolutions. The second scalar sector has the wrong bit at each site and onsite energies $d,a-d,a-d,\ldots$. Unpulsed occupations were also checked by composite Simpson integration of the explicit system and Gauss–Legendre quadrature of the scalar solution to $10^{-8}$. The first implementation included the starting spectral weight twice in this integral. That erroneously gave about $2\times10^{-14}$ and violated the bound. Removing the duplicate factor and adding the independent occupation check fixed the discrepancy. No random sampling was used for these predictions.

For each device make three independent groups of 100,000 launches. Measure the unpulsed final source, the unpulsed two-site occupation at a time uniform on the probe interval, and the pulsed reference outcome. Calibrate pulse duration and axis, bit readout, site assignment, timing and losses to a combined bias at most 0.001 per mean. Simultaneous half-width 0.009 fails with probability at most $12e^{-12.8}$. Use the upper endpoints on the right of the box, including a conservative upper $L_d$ if the gap is uncertain. At the predicted means those enlarged bounds are 0.236 and 0.176. Reject a candidate if the **lower** confidence endpoint for its wrong-outcome probability exceeds its corresponding bound. A failure may also indicate an extra coupling or readout error. Standard quantum mechanics and a coherent array with the same internal mode structure agree. The pulse is a new control, and identifying a gap in clock units does not derive the energy per unit frequency.
