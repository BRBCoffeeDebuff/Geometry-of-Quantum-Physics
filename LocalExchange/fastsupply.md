# 86C · A fastest wave can hide a swap

[Index](README.md) · [Prior work and test design](fastsupply-protocol.md) · [Program](fastsupply.py) · [Data](fastsupply-data.csv) · [Phase comparison](fastsupply-trials.csv) · [Replay](README.md#replay)

Imagine two pulses, one incoming and one held locally. Two simple devices can take them to the same final arrangement in the least possible time. One connects the incoming pulse straight to the pad. The other connects it to a storage mode and connects the store to the pad. Equal coherent pulses hide the swap. Even a perfectly timed holographic movie of the original run cannot separate them.

There is also a positive result. **If the incident wave starts with more than half the action, some direct transfer is necessary** under the fastest-motion conditions below. For 80% incident and 20% stored, at least 48% of the initial total goes straight to the pad. That is 60% of what the pad receives.

![Direct contribution interval and a phase test with equal incident and stored shares](fastsupply.png)

## What the minimum time buys

Use four physical modes $S,X,Y,D$ for the incident wave, two stores and the pad. Treat their names as orthonormal vectors. Let $B=(X+Y)/\sqrt2$, $C=(X-Y)/\sqrt2$. The total store spans both. Put $a=\sqrt p$, $b=\sqrt{1-p}$ and

$$
u=aS+bB,\quad v=aD+bC,\qquad
w=bS-aB,\quad h=bD-aC.
$$

These are four orthonormal vectors. The specified observed history is $z(t)=u\cos t+v\sin t$, ending at $F=\pi/2$. Source and pad fractions are $p\cos^2 t$ and $p\sin^2 t$. The store has fraction $1-p$ throughout, with internal redistribution. Its final individual mode powers match the initial ones. Achieving this requires two distinct coherent storage directions when both shares are nonzero.

Let $i\dot z=Hz$ with fixed Hermitian $H$ of operator norm at most one in a common rotating frame. If the physical half bandwidth is $\Omega$, then $t=\Omega\tau$ with laboratory time $\tau$. The ray speed is $\|(I-zz^\dagger)\dot z\|\le1$, while orthogonal endpoints have distance $\pi/2$ under $\arccos|\langle u,v\rangle|$. This motion saturates both bounds. Its length is in wave space, with no spatial shortcut implied.

**The unmeasured freedom.** A fixed generator is determined on the span of the entire observed complex orbit by $Hz=i\dot z$. This span is invariant by differentiation, so its orthogonal complement is also invariant by Hermiticity. Any allowed independent generator on that complement works. On our plane $Hu=iv$, $Hv=-iu$. Consequently

$$
D^\dagger H S=ip+(1-p)h^\dagger H w .
$$

The direct current $2\operatorname{Im}(\bar z_D H_{DS}z_S)$ integrates to $p\,\operatorname{Im} H_{DS}$. Since $|h^\dagger H w|\le1$,

$$
\boxed{\quad p(2p-1)\le Q_{D\leftarrow S}\le p.\quad}
$$

This holds with additional unobserved dimensions as long as the same history and whole-device bandwidth bound hold. It bounds one signed current. The net source debit remains $p$. Without a bound on the unoccupied frequencies this proof of the interval fails.

To attain every point, take the complementary block in order $(w,h)$ to be

$$
\begin{pmatrix}\sqrt{1-r^2}&-ir\\ir&-\sqrt{1-r^2}\end{pmatrix},\qquad -1\le r\le1.
$$

It squares to identity and has eigenvalues $\pm1$. Thus even the full spectrum and Hilbert–Schmidt cost are identical throughout. The integral is $p[p+(1-p)r]$. For $p\le1/2$, setting $r=-p/(1-p)$ removes the direct link altogether. For $p=1$ all energy flows directly. With a nonstationary observed ray and known spectrum, fewer than four dimensions cannot give two distinct fixed Hermitian generators on the same phase-referenced history. At least two dimensions are already fixed and trace determines a one-dimensional remainder.

This is a stronger obstruction than freedom to vary the couplers during the sweep. The physical source and pad are held fixed in the calculation. Merely rotating the coordinates of the two stores leaves their combined current into the pad unchanged.

## A phase test that failed, and one that works

Take $p=1/2$. At $r=+1$ the two rotations are $S\to D$ and $B\to C$. At $r=-1$ they are $S\to C$ and $B\to D$. Add a phase $\phi$ on the store before running. The two **final** waves are

$$
(D+e^{i\phi}C)/\sqrt2,\qquad (e^{i\phi}D+C)/\sqrt2 .
$$

The pad alone always sees half. A store sign flip gives opposite overall signs. Every internal comparison then fails at the end. A balanced real sum gives $(1+\cos\phi)/2$ for either candidate at any phase. In contrast the projection onto $(D+iC)/\sqrt2$ gives $(1\pm\sin\phi)/2$. At a quarter turn the outputs are perfectly separated. At the additional phase $0.37\pi$ the fractions are 0.95888 vs 0.04112. This requires coherent access to the pad before irreversible amplification.

On a bench use a calibrated phase delay and balanced mixer, verifying its quadrature on known injected waves. Check relative phase drift and loss in both inputs. For a follow-up with independent one-excitation launches, require an absolute total probability error at most 0.10 and preselect the quarter-turn output only. A fraction above 0.5 rejects the negative extreme and below 0.5 rejects the positive one, within the candidate pair. Even 20 launches give at most $\exp(-2\cdot20\cdot0.4^2)<0.0017$ wrong-side probability for each calibrated extreme. Leave ties open, bracket all misses both ways, and make no discovery claim from the exploratory phase choices. Neither ordinary wave optics nor quantum theory is rejected by distinguishing these devices.

A numerical solution with independently integrated currents and a direct matrix exponential checks the complete wave and extrema to $10^{-9}$ across nine input shares, intermediate complementary couplings and exact cancellations. The phase table includes the failed sign test. All data are deterministic. The proof makes no prediction for a new action unit. Next remove the store and test what a **nearly** fastest arrival alone can certify.
