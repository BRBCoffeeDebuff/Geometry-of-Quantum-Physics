# 63B · Returning a mark can hide a temporary erasure

[Index](README.md) · [Prior work and test design](borrow-protocol.md) · [Program](borrow.py) · [Data](borrow-data.csv) · [Live control](borrow-live.csv) · [Checks](borrow-tests.csv) · [Trajectories](borrow-series.csv) · [Replay](README.md#replay)

A switch is already up. We want to measure what that costs while leaving it up. There are two ways to interpret this request, with different answers.

A common probe that strictly preserves the sum of uncoupled energies throughout cannot tell the two proposed gaps apart. If return at the end is enough, a familiar three-level phase experiment gives a perfect answer for these two gaps. **Halfway through, the chance of finding the mark missing is 37.5%.** No continuous monitoring is implied. Check the midpoint on separate runs.

![The final readings are opposite and the bare energy returns. At the midpoint the two possible gaps give the same chance of a missing mark](borrow.png)

## The stricter experiment

Use [62S](offset.md). In units $J=\hbar=1$ the wave plus detector Hamiltonians satisfy $H_2-H_1=\Delta Q$, with $\Delta=1$, $Q=B-P$, $B$ the bit-up projection and $P$ the projection onto the far side. The wave starts on the near side with the bit down. Both Hamiltonians preserve $\mathcal R=\ker Q$, where they agree. With a fixed probe Hamiltonian $K$, impose on the same interaction $V(t)$ the [usual strict condition](borrow-protocol.md)
$$
[V(t),H_j+K]=0,\qquad j=1,2.
$$
Identities on other factors are implicit. Subtraction gives $[V(t),Q]=0$. Therefore both complete evolutions preserve $\mathcal R$ tensored with the probe and agree there. Every final measurement agrees even during passage. A stored mark with the link off and wave beyond it is in this subspace too. If the wave has been discarded and the stable bit is probed alone, use $H_j=d_j B$. Now $[V,B]=0$. On a set bit the unknown contribution is a scalar phase, and no readout can see it.

This argument works with an energetic or coherent probe too, if it obeys the common condition. It does not cover a coupling proportional to the unknown energy by construction, different auxiliary Hamiltonians or access to states outside the reachable sector. A direct measurement of **which position the bit occupies** is entirely consistent with this result.

## A cycle that returns the mark

Take the stable separated bit alone. Supply a probe with ground directions $r,b$, excited direction $e$ at energy $h=0.75$, and initial state $(r+b)/\sqrt 2$. This is a passive ground state in the thermodynamic sense. Preparing a pure direction within a degeneracy and reading it are still resources. Use
$$
H_0=d B+h|e\rangle\langle e|,\qquad V=g(|1,b\rangle\langle0,e|+\mathrm{h.c.}).
$$
This is the [known detuned bright and dark state cycle](borrow-protocol.md). The $r$ direction is a reference. In the other two states remove the energy $d$. Put $\delta=h-d$, $\Omega=\sqrt{g^2+\delta^2/4}$. Exponentiating the remaining matrix with diagonal $0,\delta$ and off-diagonal $g$ gives the relative bright amplitude
$$
A(t)=e^{-i\delta t/2}\left(\cos(\Omega t)+i\frac{\delta}{2\Omega}\sin(\Omega t)\right).
$$
For $d=0.25,1.25$ choose $g=\sqrt3/4$ so $\Omega=1/2$ for both. At $T=2\pi$ the off-diagonal propagation vanishes and $A(T)=+i,-i$ respectively. The two returned probe states $(r\pm i b)/\sqrt2$ are orthogonal. Project on the plus state. A bit initially down stays down with an unchanged ground probe and gives rate $1/2$. A previously established mark matters. For a classical mixture with common marked fraction $f$ the rates per original launch become $(1\pm f)/2$. The cycle preserves each bit value at the end but can dephase their superposition.

The final unitary commutes with $H_0$ on the full space for both gaps. The two unitaries differ because the two free Hamiltonians acted during the cycle. The common interaction itself has commutator norm $g|\delta|$. From a set mark the temporary missing probability and the bare-energy change are
$$
p(t)=\frac{g^2}{2\Omega^2}\sin^2(\Omega t),\qquad
\Delta\langle H_0\rangle=\delta p(t)=-\langle V\rangle_t .
$$
At $\pi$ the changes are $+0.1875,-0.1875$. The ideal abrupt switches of $V$ each have zero mean work on this input since its expectation vanishes at the two times. Timing, the reference, separation from the line, control fluctuations and resetting the probe are not supplied by that statement. A stationary, continuously undisturbed readout has not been constructed.

## Checks and instrument

Run **python3 -B borrow.py** here. Matrix exponentials, the two-state solution and DOP853 propagation agree within $10^{-9}$ including [40 random comparisons](borrow-tests.csv) at seed 630201. [Remove the reference](borrow-data.csv) and the final yes rates are both one half. Mistune $h$ to 0.9 and the final mark loss is about 2%. Ending 5% early also loses the exact return.

A failed first control on the [six-site live line](borrow-live.csv) coupled the common $d=0$ chain operator $H$ to a degenerate probe flip. Its commutators were nonzero outside the occupied subspace, even though all observed states agreed. Indeed $H$ flips between the two wrong pairings outside $\mathcal R$. Restricting it to $\Pi_{\mathcal R}H\Pi_{\mathcal R}$ gives a genuinely commuting example. A bare transverse bit flip coupled to the probe instead breaks confinement and the responses separate.

On independent prepared marks measure the final plus rate, final absence rate and midpoint absence rate on separate launches. The predictions are $(1,0,0.375)$ and $(0,0,0.375)$. Calibrate $g,h,T$, phase reference, initial mark quality, loss and readout separately. With 5,000 trials per rate, retain missed reads using a predetermined outcome and count their bias in a 0.01 allowance. Reject that calibrated ideal cycle if any absolute error exceeds 0.05. The simultaneous sampling bound is $12e^{-16}$ by Hoeffding. A real residual contact would also challenge the isolation assumption. All results are simulated or proved within standard quantum mechanics. A six-mode wave implementation gives the same intensity tests and supplies no discrete record law.

We have separated a timing resource from strict conservation. We still calibrated the probe energy and assumed a two-level mark. Neither the cyclic phase nor the stored energy determines a universal action scale.
