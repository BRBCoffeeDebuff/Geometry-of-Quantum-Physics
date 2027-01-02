# 87Q · Every branch retains a signal

[Index](README.md) · [Prior work and test design](nonzero-protocol.md) · [Program](nonzero.py) · [Data](nonzero-data.csv) · [Slices](nonzero-trials.csv) · [Real continuation](nonzero-real.csv) · [Physical grid](nonzero-grid.csv) · [Replay](README.md#replay)

**At any fixed positive finite duration, a perfectly sensitive meter almost surely sees something in every active port and something left at the center.** This applies to the prescribed wave model with a share density. It is stronger than saying that an exact one-port result sometimes fails near a tie. It still gives no minimum signal size. An ordinary meter can miss a very small contribution.

![A check of the mathematical continuation and a separate physical intensity plot](nonzero.png)

The right panel shows the center with real shares. The left checks a proof technique. To see whether a formula can vanish throughout a range, extend it to complex inputs where the answer becomes particularly easy to distinguish from zero. No physical wave is sent along that extension.

## Precise result

Use one central launch in [Note 12](../PhaseRouting/README.md). Fix $m\ge2$, all $p_i>0$ normalized, and **any** $0<T<\infty$. Use the given scaled generator with $d_i=X_i/(X_i+p_i)$ and links $.40\sin^2(\pi s)/\sqrt m$. The shares have a density relative to the simplex. No phase scan, adiabatic approximation or lower gap bound is needed.

All $|U_{i0}|^2$ and $|U_{0i}|^2$, including $i=0$, are simultaneously positive almost surely. Each individual leaf intensity has an absolutely continuous scalar law, forward and reverse. This makes $0<q<1$ almost surely for **every** such duration. Consequently the ensemble long-first limit in [87P](twoorders.md) holds along every duration sequence tending to infinity by dominated convergence, with no exceptional-duration proviso. There may still be exceptional shares depending on $T$. No assertion of uniformity over all durations for a single draw follows.

## Proof of the missing nonidentity

Fix a leaf $i$ and a different compensating leaf $j$. Hold the other shares fixed in the interior and write $X_i+X_j=S>0$. Parameterize the line by

$$
 w=d_i,\qquad X_i=p_i w/(1-w),\qquad X_j=S-X_i .
$$

All other frequencies remain bounded as $w\to\infty$, since $X_j\to S+p_i$. The propagator entries are holomorphic on the connected complex plane minus the finite poles, by locally uniform convergence of the time-ordered series. The [earlier audit](../PhaseRouting/FollowUp/audit.md) explains why nonidentity matters. We must prove it at the **specified** $T$, without varying $T$.

Set $w=i\lambda/T$ with positive real $\lambda$ tending to infinity. Multiply the evolving column by $e^{-\lambda s}$. Denote the selected leaf by $z$, the remaining coordinates by $y$, and the central unit vector in the latter space by $a$. With $v(s)=-iT(.40/\sqrt m)\sin^2(\pi s)$ the equations become

$$
 z'=v(s)a^t y,\qquad y'=(B(s)-\lambda I)y+v(s)a z,\qquad (z(0),y(0))=(0,a).
$$

The transpose is intentional. Analytic continuation does not conjugate the complex parameter. $B$ is uniformly bounded for large $\lambda$. Its propagator $W(s,t)$ satisfies $W=I+O(s-t)$ uniformly on $0\le t\le s\le1$. Write

$$
 y(s)=e^{-\lambda s}W(s,0)a+
 \int_0^s e^{-\lambda(s-t)} W(s,t)a v(t)z(t)\,dt .
$$

After substitution and integration of $z'$, the second term defines a linear operator on $z$ of supremum norm $O(1/\lambda)$ by the exponential kernel. The first contributes $O(\lambda^{-3})$ since $v(t)=c t^2+O(t^4)$ at entry with $c=-iT(.40/\sqrt m)\pi^2$. Thus $\|z\|_\infty=O(\lambda^{-3})$, and the operator contributes only $O(\lambda^{-4})$. Uniformly for $s\ge1/2$,

$$
 z(s)=2c\lambda^{-3}+O(\lambda^{-4}),
$$

using $\int_0^\infty t^2e^{-\lambda t}dt=2/\lambda^3$. Insert this back into $y(1)$. The first half is exponentially suppressed and $v(1-t)=ct^2+O(t^4)$ at exit. Hence

$$
 e^{-\lambda}U_{i0}=2c\lambda^{-3}+O(\lambda^{-4}),\qquad
 e^{-\lambda}U_{00}=4c^2\lambda^{-6}+O(\lambda^{-7}).
$$

Both leading coefficients are nonzero. Transposing the propagator reverses the order of its symmetric generators. The same endpoint estimates for the reversed schedule cover $U_{0i}$. None of these amplitudes can vanish identically on the physical interval. Their isolated zeros have length zero. Integrating over the other coordinates and taking a finite union proves simultaneous positivity.

## Why a leaf cannot be constant even at a nonzero value

Along the same line take $w$ large and **real**. The continued frequencies are real and the evolution unitary. The selected final amplitude is the integral of $e^{-iTw(1-s)}v(s)y_0(s)$ with $y_0$ now the unscaled center. Its derivative $y_0'$ is bounded independently of $w$ by the center equation and unitarity. Integration by parts gives $U_{i0}=O(1/w)$. The reverse works likewise. A constant physical squared magnitude would continue as the holomorphic product $F(w)\overline{F(\bar w)}$ to that real tail. Its constant must be zero, already excluded.

On each slice the real analytic intensity has isolated critical points. Off them the inverse function theorem and a countable interval cover pull back any null set to a null set. Integrate over slices for the full density. This gives a scalar density, possibly unbounded. The joint vector of all $m$ leaves lives on at most $m-1$ input dimensions. We have not yet excluded a constant **positive** center using this last argument.

## Checks and practical limit

Run **python3 -B LocalExchange/nonzero.py**. The deterministic calculation integrates the scaled equations as a full matrix generator acting on one column. At $\lambda=512$ the relative leading-term errors were below .047 for the center and .057 for the leaves including reverse. At $\lambda=16$, independent exponential time slices reduced the worst relative discrepancy from .00130 at 128 steps to .000021 at 1,024 steps or less. The real continuation table shows decoupling. The 101 share points per duration are checks, not trials. Disconnecting the selected link removes its signal. Replacing the pulse by a constant changes the endpoint powers from 3 and 6 to 1 and 2. An atom in the input, a zero-duration run or a thresholded output can defeat the density conclusion.

At the 70/30 tie and $T=4$ the physical intensities (center, port 1, port 2) are (.494618,.252691,.252691), cross-checked against [direct torques](twomirrors-data.csv). In one controlled launch, with simultaneous .005 hard budgets on normalized readings including preparation, loss and pickup calibration, reject this specified sweep if any discrepancy exceeds .00501. All three should be above .24. Retain saturations and below-range readings as intervals. An inability to resolve a tiny signal elsewhere cannot establish a zero. Standard waves and expected occupations of the corresponding coherent quantum experiment agree. This is a failure of literal exclusive transfer for the smooth implementation, with no photon-count prediction.
