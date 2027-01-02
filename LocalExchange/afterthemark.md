# 91B · Heat can keep arriving after the mark

[Index](README.md) · [Prior work and test design](afterthemark-protocol.md) · [Program](afterthemark.py) · [Data](afterthemark-data.csv) · [Meshes](afterthemark-mesh.csv) · [Stops](afterthemark-stops.csv) · [Buffer](afterthemark-control.csv) · [Power](afterthemark-power.csv) · [Replay](README.md#replay)

**A receiver can keep every bit of heat it collects and still hide wide variations in its final payments.** A mark need only occur before the receiver has finished collecting. Some trials put a full unit into the load at the mark and continue to absorb. Others put a smaller amount in and stop there. Change the proportions with the mark time and the mean payment can be exactly the same at every stop as for a single photon.

For example, require every mark to deliver at least half a unit immediately. Allow continued uptake at up to the incoming rate. A suitable device can have final payments from .5 up to nearly 2, with variance .35808. Once an amount enters the load it stays there.

![Different irreversible trajectories, and the largest possible variance versus allowed continuing uptake](afterthemark.png)

## A causal construction

Normalize by one pulse energy. Use [90Z's unannounced prefixes](firstbill.md), uniform first mark $T$ and initial balance $1-T$. Each device has one unit available when it marks. Before $T$ the load is empty. Let $J$ be the irreversible jump at $T$, constrained to $a\le J\le1$, with $0\le a<1$. Afterward the load increases at a measurable rate between zero and $\gamma\le1$ per unit of incoming energy. No further jumps, refunds or transfers from hidden stores. The unused portion may go to a dump. Require $\mathbb E Y_x=x$ for every stop $0\le x\le1$.

Put $k=\gamma/(1-a)$. Conditional on a mark at $t$ choose the active history with probability $e^{-kt}$.

| History | At the mark | At later stop $x$ |
|---|---:|---:|
| Active | 1 | $1+\gamma(x-t)$ |
| Other | $a$ | $a$ |

Choose the history before the gate using $T$ and an extra uniform draw. This table uses no future input. At $x$ the mean rate is
$$
 a+(1-a)e^{-kx}+\gamma\int_0^x e^{-kt}\,dt=1.
$$
The first two terms are new jumps and the third is continued uptake. At $a=0$ some marks have zero energy. For every $a>0$ all marks commit positive heat. The comparison does not equate a mark to a photon in advance.

## The exact boundary

At full exposure put $b_*=(1-e^{-k})/k$, with value one for $k=0$. The largest possible variance is
$$
 \boxed{\operatorname{Var}(Y_1)\le(1-a)^2(k+b_*-1).}
$$
The same construction maximizes expectations of all convex functions at **every** stop. At $\gamma=0$ the result is forced fixed payment at each mark. At $a=1$, treated separately, the required mean leaves no room for further increases.

### Proof by ranking loads

Subtract $a$ from each marked load and divide by $1-a$. This residual jumps in $[0,1]$, subsequently fills at rate at most $k$, and has mean $x$ on the original ensemble, including unmarked trials. Consider any group of probability $b$, even selected using the final outcome. Write $z(t)$ for its conditional membership probability given $T=t$, and $Q(t)$ for the rate at which the group contributes to the overall residual mean. Then
$$
 \int_0^1 z=b,\qquad 0\le Q(t)\le\min\left(1,z(t)+k\int_0^t z(u)\,du\right).
$$
The first upper bound is the entire mean supply, by positivity. The second counts new marks and all previously marked members able to continue.

Fix a stop $x$. If $b\ge\int_0^x e^{-kt}dt$, the active histories up to $x$ fit inside the group and supply the entire residual mean $x$. Otherwise choose $c<x$ so that $b=\int_0^c e^{-kt}dt$. Up to $x$ put $w(t)=e^{-k(c-t)_+}$. Multiply the first bound by $1-w$ and the second by $w$. Integrating and exchanging the order of the two time integrals gives
$$
 \int_0^x Q\le c-b+\int_0^x z(u)\left[w(u)+k\int_u^x w(t)\,dt\right]du
 \le c+kb(x-c).
$$
The bracket equals $1+k(x-c)$ for $u\le c$ and is smaller later. The earliest active histories through $c$ attain equality. At zero rate take $c=b$. Restoring the baseline adds at most $a\min(b,x)$ to the rescaled upper sum. The same ordering of active, other marked, then unmarked histories attains both bounds together.

This maximizes every upper quantile integral. Maximizing that integral minus $b$ times a strike over $b$ gives the expected positive excess above the strike. Convex functions on the bounded interval follow by piecewise linear approximation. At $x=1$ the residual second moment is $\int_0^1 e^{-kt}(1+k(1-t))^2dt=k+b_*$. Subtract its squared mean and restore the scale to obtain the formula.

### What fails if only the accumulated supply is bounded?

At $a=0,\gamma=1$, let $u(x)=1+x-\sqrt{1+x^2}$. Load $1+x-T$ when $T\le u(x)$ and zero otherwise. The boundary grows, never exceeding $x$. Each trajectory waits, then releases stored energy in a **later jump**, then fills at unit rate. The mean is $u(x)(1+x)-u(x)^2/2=x$. The final variance is .723858, exceeding the rate-constrained .632121. Every path obeys the total energy budget. The prohibition on later jumps matters.

## Test and comparison

With one narrowband photon in equal temporal bins, ideal absorption gives a whole payment at its mark with no further uptake. The cumulative probability of a response at fraction $x$ is $x$. The proposed receiver has these same two mean curves. Its expected extra payment after the tag is $(1-a)(1-b_*)$. At half-unit minimum and full rate the difference is .28383. A shutter that cuts the drive immediately upon the mark removes the extra term, provided no stored energy can then arrive. In practice record the difference between full heat and heat irrevocably committed by the tag using time-resolved accounts. Use an independently calibrated gate or an isolated test of interrupted uptake to control response delay.

For 2000 independent full pulses score the post-tag increment clipped to $[0,1]$, counting absent, missed and ambiguous records as zero. Reject the no-further-uptake null if the mean exceeds $.02+\sqrt{\log(200)/4000}=.056395$ approximately. One-sided risk is .005 given the verified .02 upward allowance. This must cover finite timing resolution, thermal lag, repeated excitation, dark heat, guard intervals and extra photon tails. No response after the tag is only one allowed member of this family. At $a=0,\gamma=.12$ the extremal forecast gives power .938 (5000 repetitions, standard error .0034). At .08 it never rejected.

Run **python3 -B LocalExchange/afterthemark.py** in the [pinned environment](README.md#replay), seed 91002. Independent time-cell linear programs give subgroup values through 128 intervals with before-cell filling and end-cell jumps. They agree with the discrete geometric-series solution within $10^{-8}$. The [mesh table](afterthemark-mesh.csv) separates this from the continuum error. Quadrature verifies the mean curves and final variance. Direct simulation uses 300000 histories per parameter pair, with 40 endpoint comparisons. No observed data.

**Decision.** Irreversibility alone fails. The actual rate and amount of later uptake could still quantify the error of the fixed-payment picture.
