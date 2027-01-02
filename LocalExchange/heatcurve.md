# 90M · How the heat threshold changes the shape of silence

[Index](README.md) · [Prior work and test design](heatcurve-protocol.md) · [Program](heatcurve.py) · [Data](heatcurve-data.csv) · [Contours](heatcurve-boundary.csv) · [Witnesses](heatcurve-witness.csv) · [Precision](heatcurve-precision.csv) · [Probes](heatcurve-probes.csv) · [Resolution](heatcurve-resolution.csv) · [Finite response](heatcurve-finite.csv) · [Replay](README.md#replay)

**The boundary of silence bends the wrong way once the threshold is high enough.** Use a layer that follows the power almost instantly, with negligible cooling over the gate. Divide the input into equal intervals of duration $\Delta$ in which the fields are constant. A very bright interval contributes at most $S=P_s\Delta$ of heat. Below or at **half of that one-interval amount**, averaging any two silent waveforms leaves the counter silent. Above it, whenever the counter can fire, two silent waveforms can have an average that fires.

Take two equal intervals. Illuminate just the first in one experiment and just the second in another. In units with saturation power one, use field amplitude 3 and threshold one. Each input contributes $9/10$. The coherent average has amplitudes $(1.5,1.5)$ and contributes $18/13$, above the threshold. The average has only half the incident energy. A detector that saturates favors the more evenly spread light.

![Heat contours in two field coordinates and response to two equal disjoint pulses versus their average](heatcurve.png)

## Exact limit and domain

Take the stationary layer fraction of [90L](hotlayer.md) on each slot. For $n\ge2$ write
$$
 F(z)=\sum_{i=1}^n f(|z_i|),\qquad f(r)=\frac{r^2}{1+r^2},\qquad
 H=H_{\rm trip}/(P_s\Delta).
$$
The amplitudes $z_i$ are in units $\sqrt{P_s}$. The closed sublevel $F\le H$ is convex for $0\le H\le1/2$ and nonconvex for $1/2<H<n$. Above or at $n$ every signal is silent. With only one coordinate all sublevels are disks or trivial. The strict sublevel has the same nontrivial cutoff by nesting or by strict witnesses. Since global phase has no effect, the [three-phase count inequality](threequiet.md) applies in the low-threshold region under its other assumptions. Nonconvexity alone does not prove a count violation.

## Boundary calculation

Identify $\mathbb C^n$ with $\mathbb R^{2n}$. For $0<H<n$ the closed sublevel is connected by radial contraction. Its smooth boundary has nonzero gradient. By [Weber and Reissig's Theorem 3.1](heatcurve-protocol.md), convexity is equivalent here to nonnegative second derivative in every tangent direction at every boundary point. The phase-transverse eigenvalues of each Hessian block are $2/(1+r^2)^2$ and the radial eigenvalue is
$$
 f''(r)=2(1-3r^2)/(1+r^2)^3 .
$$
At zero both eigenvalues are 2. Write $y_i=f(r_i)$. Only a coordinate with $y_i>1/4$ can supply negative curvature. If $H\le1/2$ there is at most one. In its absence the result follows immediately, including two equal contributions of $1/4$.

Let $y_1>1/4$ be that exceptional contribution and let $v_i$ be radial perturbations. Tangency is $\sum f'_i v_i=0$. For all the others Cauchy–Schwarz gives
$$
 (f'_1 v_1)^2\le\left(\sum_{i>1}\frac{(f'_i)^2}{f''_i}\right)
                     \sum_{i>1} f''_i v_i^2,\qquad
 \frac{(f')^2}{f''}=2G(y),\quad G(y)=\frac{y(1-y)}{1-4y}.
$$
On $[0,1/4)$ the ratio $G(y)/y$ is positive and increasing, so $\sum_{i>1} G(y_i)\le G(\sum_{i>1}y_i)\le G(1/2-y_1)$. Direct cancellation gives $G(y_1)+G(1/2-y_1)=-1/4$. Consequently the positive cost in the other coordinates covers $-f''_1 v_1^2$. If all those derivatives vanish, tangency forces $v_1=0$. This proves sufficiency even though the heat function itself need not be convex there.

Conversely at $1/2<H<n$ choose two equal contributions in $(1/4,1)$ and distribute the rest so the sum is $H$. For $n=2$ just use $H/2$ twice. For $n>2$ take the common value strictly between $\max(1/4,(H-n+2)/2)$ and $\min(1,H/2)$. Equal and opposite radial perturbations give negative tangent curvature. Small perturbations in either direction reduce heat, so both inputs lie strictly inside. Rescaling both slightly outward preserves that inequality while putting their average strictly outside.

## The time resolution is a physical premise

If the available duration is $T$ and $H_{\rm trip}=0.1P_s T$, the slot threshold is $0.1n$. At five intervals the proof still works. At six it fails. This is a change of the **allowed inputs**. Subdividing an unchanged pulse in software does not alter the detector. For an instantaneous response and arbitrary waveforms, the equal-step subspaces alone show nonconvexity for every $0<H_{\rm trip}<P_sT$ by choosing $n$ large enough. A fixed nonzero layer relaxation time invalidates that limiting argument.

In the [finite-rate check](heatcurve-finite.csv) with cooling $g=0.002$, the amplitude-three example still has two silent endpoints and a firing midpoint at $a=\tau_a/\Delta=0.01$. At $a=0.3$ the earlier endpoint fires too. At $a=10$ the average stays silent. Indeed $x'\le 2.25/10$ along that average, so its heat throughout the two-slot gate is at most 0.45 from a cold start. This rules out transferring the example blindly to a slower detector.

## Check and decision

Use **python3 -B LocalExchange/heatcurve.py** in the [pinned environment](README.md#replay), seed 90013. The test projects the real Hessian onto the tangent space and evaluates heat directly on separate chords, including complex phases and 17 intervals. Ordinary comparisons use tolerance $10^{-9}$. The witness at $H=0.50001$ has a smaller margin and a [separate 60-digit check](heatcurve-precision.csv). An early numerical construction at large $H$ put individual contributions at one, requiring infinite amplitude. The final high-level witness distributes the heat evenly there.

For a deterministic analogue, probe the two endpoints and their coherent average at amplitudes 1 and 3. Measure input power, slot duration, relaxation, baseline and the trip setting independently. A single calibrated contradiction with combined heat error under $0.05S$ rules out the specified ideal response for that probe. A fluctuating device needs a noise model. At amplitude 1 the expected endpoint and mean heats are 0.5 and 0.4 in units of $S$. At amplitude 3 the ordering reverses. This comparison probes absorption, with no photon-count claim.

**Decision.** There is a precise geometric threshold for the fast-layer limit. It scales with the shortest independently variable interval. A physical recovery scale must be retained before using the result on continuous pulses.
