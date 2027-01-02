# 81K · Perfect guesses at the correct rates

[Index](README.md) · [Prior work and test design](raterestriction-protocol.md) · [Program](raterestriction.py) · [Data](raterestriction-data.csv) · [Failed lift](raterestriction-lift.csv) · [Mixer](raterestriction-gate.csv) · [Grid](raterestriction-grid.csv) · [Trials](raterestriction-trials.csv) · [Replay](README.md#replay)

**Require the right answer frequencies as well as a perfect prediction and four perfect checks.** A receiver can meet all three conditions. It needs a clue about which signal was sent. The largest possible average overlap of the four check waveforms with the target is exactly

$$
 \boxed{\ \bar O_{\max}=(36+11\sqrt2)/62=0.8315540191\ldots\ } .
$$

The corresponding [limit without matching the target rates](separateprobes.md) was 85.3553%. The change looks modest. Yet the new receiver also gets the entire pair of early signs right on the target and can reproduce the continuous reserve reading there. It needs only four real wave components. It cannot pay all the checks from the same single spare pulse with our wiring.

![The extra constraint from looking at both plus probes. Required and simulated sign probabilities at the four output ports.](raterestriction.png)

## What the instrument does

Two signals carry different information. The qubit carries a direction. Another two-component wave carries a clue to the preparation. A fixed four-port mixer acts on their tensor product. A single measured port supplies two answers. Only **after** the port is recorded does a coin decide which answer to read. No copy of a qubit is made. This is a prescribed quantum measurement or a programmed analogue with a separate sampling rule.

On the target the pair has probabilities $(0,l,l,c)$ in order $++,+-,-+,--$, with $c=1/\sqrt2$, $l=(1-c)/2$, $h=1-l$. To supply a store reading, use a fresh uniform value inside the interval $(h,1)$ for $+-$, $(0,l)$ for $-+$, and $(l,h)$ for $--$. The mixture is uniform on $(0,1)$. Call this reserve $A$ and set $B=1-A$. Thus the signs, the early reading and the later choice have exactly the joint law of [the planar controller](priceofchoice.md) on target launches. Actual payment still requires the stipulated drive. The fresh uniform draw is an added resource.

The $++$ port occurs on some probes. Both possible later plus payments would require a local reserve of at least $h$ on different pads. Their sum exceeds one. The simulation sets both reserves high on that branch. This does not affect the target. The theorem fixes sign calibration on the probes, with no requirement on their reserves, on unmatched answers or on the total power spent.

## Hypotheses

Use [81J's private product inputs](separateprobes.md), including arbitrary mixed tag states, with the **same** target, arbitrary early apparatus and unconstrained later measurements. Put $s=\sqrt l,\ z=\sqrt h$. In the qubit basis with target $(1,0)$ the probes for question $\epsilon=\pm1$ are
$$
 p_\epsilon=(s,\epsilon z),\qquad m_\epsilon=(z,-\epsilon s).
$$
They must return plus and minus respectively when matched. The target must give plus with probability $l$ at either question, and its later sign must always equal the corresponding early prediction. Let $O_+,O_-$ be the two means of $\operatorname{tr}(\tau\omega_i)$ for the plus and minus probes. We seek $\bar O=(O_++O_-)/2$.

## The new constraint from both plus probes

Purify the target tag $\tau$ as $T$, retaining any reference untouched. For each plus probe project $T$ onto the support of that probe's tag on the receiver side. Write these two projections as $\phi_i$ and let $F=(\|\phi_1\|^2+\|\phi_2\|^2)/2$. Then $O_+\le F$ because a density operator is bounded by its support projection. Also $\langle T,\phi_i\rangle=\|\phi_i\|^2$.

Let $V$ be the isometry recording the early branches as in [81I](targettime.md). Write $y_i=V(\phi_i\otimes p_i)$ with $p_i$ denoting the appropriate plus ray and $x=V(T\otimes(1,0))$. On each branch where the target predicts minus for question $i$, the corresponding components of $x$ and $y_i$ are orthogonal. Indeed the final effect must give opposite answers with certainty there. Zero average calibration error extends to every vector in the probe tag support by positivity.

Project $x$ onto the union of the branches predicting at least one plus. Its squared norm is at most $2l$ by the two required marginal rates. This projection keeps its inner product with $y_1+y_2$, which is $2sF$. Cauchy–Schwarz yields
$$
 2F^2\le\|y_1+y_2\|^2
 =2F-2c\,\Re\langle\phi_1,\phi_2\rangle
 \le 2F-2c(2F^2-F).
$$
The equality uses $\langle p_1,p_2\rangle=-c$. The last inequality follows from $\|\phi_1+\phi_2\|^2\ge4F^2$. Consequently
$$
 \boxed{O_+\le F\le(1+c)/(1+2c)=c.}
$$
The two plus probes cannot both be too similar to the target. This is stronger than applying the four individual checks separately.

## The best remaining minus probes

Evaluate the receiver on virtual qubit inputs with a fixed tag $\tau$. Its two effective measurements are compatible by [81H](oneblind.md), since $d=0$. As in [81J](separateprobes.md), each virtual effect dominates the projector of the matching eigenstate multiplied by that probe's overlap. Average these constraints with their conjugates and with their images under exchanging the questions and reflecting the qubit by $Z$. Positivity, parent feasibility and the rates are preserved. The plus effects become
$$
 B_\epsilon=\begin{pmatrix}l&\epsilon t\\\epsilon t&r\end{pmatrix}.
$$
The two required projector multipliers become $O_+$ and $O_-$. The joint $++$ effect after averaging is diagonal. Subtract it from either plus effect. The remaining mixed-sign effect has diagonal at most $l$ and $\min(r,1-r)$ since $C_{--}=I-B_+-B_-+C_{++}\ge0$. Hence $t^2\le l\min(r,1-r)$. Conversely $C_{++}=\operatorname{diag}(0,\max(0,2r-1))$ suffices for this compressed pair.

For a positive effect $B$ the largest $q$ with $B\ge q|p\rangle\langle p|$ equals $\inf_{\langle p,v\rangle=1}\langle v,Bv\rangle$. It is concave in $B$. Taking determinants gives the bounds
$$
 O_+\le A(r,t)=\frac{lr-t^2}{lh+lr-ct},\qquad
 O_-\le D(r,t)=\frac{h(1-r)-t^2}{hl+h(1-r)-ct}.
$$
Use the infimum definition for any vanishing denominator. We must also apply the separate bound $O_+\le c$.

### A supporting plane certificate

Set
$$
 b=(4c-1)/3,\quad w=s/b,\quad r_0=1-w^2,\quad t_0=sw,\quad
 \beta=(201+126\sqrt2)/961 .
$$
At this point $A=c$ and $D=(72-9\sqrt2)/62$. The concave combination $H=\beta A+D$ has $H_r=bH_t/2$, $H_t>0$ there. Direct differentiation gives
$$
 A_r=13-17\sqrt2/2,\quad A_t=16-11\sqrt2,\quad
 D_r=(-314+47\sqrt2)/1922,\quad D_t=(-336+693\sqrt2)/961 .
$$
Since $t\le s\sqrt{1-r}\le t_0-b(r-r_0)/2$, the tangent plane of $H$ never exceeds its central value over the feasible set. Since $0<\beta<1$,
$$
 O_++O_-\le(1-\beta)c+H(r,t)
 \le c+D(r_0,t_0).
$$
This proves the upper bound, independent of any numerical search.

### Why the first attempt failed

Dropping the two-plus constraint gave .835294 at $r\simeq.637649$. Trying to realize that point with the four rank-one parent effects led to an impossible inner product $-1.2422$ between normalized tag components perpendicular to the target. The [failed construction](raterestriction-lift.csv) uses the least-norm solution in each pair of allowed output ports, divides inter-probe inner products by the spin overlaps, then removes the target tag components. This failure prompted the common constraint above. The compressed plus cap there is .726509, exceeding $c$. The physical maximum also exceeds the .707107 bound one would have obtained by assuming optimal virtual calibration.

## A mixer attaining the bound

Write $k=\sqrt c,\ n=\sqrt{1-c},\ u=\sqrt{1-2w^2},\ a=k(1-b/c)/n,\ m=1/\sqrt{1+a^2}$. Use a two-component tag, with target tag $(1,0)$. The following table specifies input and output columns. The second row completes the virtual input basis.

| Tag | Qubit | Four output amplitudes |
|---|---|---|
| $(1,0)$ | $(1,0)$ | $(0,s,s,k)$ |
| $(1,0)$ | $(0,1)$ | $(u,w,-w,0)$ |
| $(k,n)$ | $p_+$ | $(n,k,0,0)$ |
| $m(1,a)$ | $m_+$ | $m(0,0,b,(z-sb)/k)$ |
| $(k,-n)$ | $p_-$ | $(-n,0,k,0)$ |
| $m(1,-a)$ | $m_-$ | $m(0,b,0,(z-sb)/k)$ |

One orthogonal mixer performs all six maps. To verify this, compare the inner products of the input tensor products with the listed outputs. The identities
$$
 un+kw=kz,\quad wb=s,\quad
 a^2=(\sqrt2-1)/9,\quad (z-sb)^2/c=c(1-a^2),\quad
 b^2+c(1-a^2)=1+a^2,\quad kb=c(k-na)
$$
give identical Gram matrices, including the opposite signs in the two plus columns. Equality of Gram matrices gives an isometry on the input span, which is four-dimensional. The measured port yields the required sign on every matched probe. Its two plus-tag overlaps are $k^2=c$ and its two minus-tag overlaps are $m^2=D(r_0,t_0)$. This attains the bound.

## Checks and decision

Run `python3 LocalExchange/raterestriction.py` with the [pinned environment](README.md#replay), seed 81011. Differential evolution and a separate boundary search check the failed relaxation. The corrected two-parameter optimization matches the analytical limit to $10^{-8}$. A separate grid checks the supporting inequality. An explicit matrix from the six columns passes unitarity, Gram and action checks to $10^{-9}$. In 1.2 million simulated starts the two target rates were .14712 and .14657, within .004 of $l$. The first two reserve moments were .49926 and .33282. No matched or prediction errors occurred.

This is a sharp **zero-error** result. Do not treat a finite sample with zero observed failures as proof that the premise holds. Use [81J's more conservative test](separateprobes.md) for imperfect records. The mixer shows how an extra mode could carry enough preparation information. It does not produce discrete counts from a continuous field or justify a universal payment. The next physical question is what survives if every calibration launch must obey the same one-spare-pulse budget as the target.
