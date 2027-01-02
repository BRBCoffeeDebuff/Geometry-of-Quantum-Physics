# 90F · How much can a faint part of the pulse change?

[Index](README.md) · [Prior work and test design](pulsearcs-protocol.md) · [Program](pulsearcs.py) · [Data](pulsearcs-data.csv) · [Tests](pulsearcs-trials.csv) · [Filters](pulsearcs-filters.csv) · [Margins](pulsearcs-margin.csv) · [Records](pulsearcs-records.csv) · [Power](pulsearcs-power.csv) · [Replay](README.md#replay)

**A counter can care about the faintest part of a pulse.** Give it two time windows and require enough energy in both. A filter that lets one part through only very weakly looks excellent on an energy meter. Yet that second window can decide every count. In the [two-window example](pulsearcs-filters.csv) the squared overlap of the pulses is 0.99999998 and the classical fields still give a double on every direct trial and none on any mixed trial.

There is a way to keep such sharp responses. Limit how much the relative phase varies across the pulse, or establish that the counters respond to only a few separate windows. Two completely arbitrary windows can be handled with seven mixer settings and a dim control transmitting 15% of the light. This costs sensitivity. Even a one percent loss of photon overlap spoils that example.

![Allowed direct power with one, two or three phase values, and a false excess persisting as unwanted transmission vanishes](pulsearcs.png)

## What must be common to the pulse

Keep the [90E source, mixer and random setting choice](dimroute.md). For arbitrary classical input fields $A,B$, use a direct control $(\sqrt t A,\sqrt t B)$ or a balanced mixture $(A\pm e^{i\theta_j}B)/\sqrt2$ with $\theta_j=j\pi/m$, $0\le j<m$. The first output takes the plus sign. The conditional double probability may be any common nondecreasing function of all the powers in both lists of bins. It can depend on the past and shared variables fixed before the fresh setting. Bins refer to actual response coordinates, possibly finer than reported gate times.

In each bin write $a=(\|A\|^2+\|B\|^2)/2$, $z=(\|A\|^2-\|B\|^2)/(2a)$ and $r e^{i\phi}=\langle A,B\rangle/a$. Then $r^2+z^2\le1$. Zero-energy bins give equality and bins with $r=0$ require no phase. In units of that bin's $a$, direct powers are $t(1\pm z)$ and mixed powers $1\pm u$ with $u=r\cos(\phi+\theta_j)$.

Suppose the phases modulo $\pi$ fit into at most $K$ arcs of half-width $h$ radians. The locations can vary from trial to trial. With $B_{\rm bins}$ bins we may always use $K=B_{\rm bins}$ and $h=0$. Set
$$
b=\lfloor(m-1)/K\rfloor,\qquad R=\max(0,b\pi/(2m)-h).
$$
The open arcs of radius $b\pi/(2m)$ around the **negative** centers each contain at most $b$ grid points because their length is $b$ spacings. This counts endpoints correctly even at equality. Since $Kb<m$, one setting stays at least $R$ away from every cancellation direction. At that *same setting* in all bins,
$$
 |u-tz|\le\cos R\sqrt{1-z^2}+t|z|\le\sqrt{\cos^2 R+t^2}\le1-t
 \quad\text{if}\quad \boxed{t\le\tfrac12\sin^2 R}.
$$
Thus both mixed powers dominate the direct ones in every bin. As in 90E the conditional direct double probability $D$ satisfies $D\le\sum_j C_j$ for the full double probabilities $C_j$. Neither phase nor winning setting enters the score.

### Why the bound stops there

Divide consecutive settings into at most $K$ nearly equal groups of largest size $b+1$. For each setting create a bin whose phase is the negative of that setting projected onto the interval of radius $h$ about its group midpoint. The cosine for its assigned setting is at least $c=\cos R$. Choose coherent scalar fields in every bin with $z=-(1-c^2)/(1+c^2)$ and $a=1$. In the assigned bin the second full output has power at most
$$
1-c\sqrt{1-z^2}=\tfrac12(1-c^2)(1-z).
$$
For every $t$ above the bound, this is strictly below $t(1-z)$. Require every second-port bin to clear a threshold strictly between those values and set a sufficiently low threshold at the first port. The direct route always succeeds and every full setting fails. This proves sharpness when enough bins are allowed. At $h=0$ identical bins within a group can be merged, so $K$ bins suffice. With unboundedly many arbitrary phases there is **no positive safe transmission** for this finite list under just binwise monotonicity.

## What the filter does and how to check it

An exact common rank-one linear filter $G=uv^\dagger$ before the choice gives the same shape $u$ times a scalar in each arm. Then $K=1,h=0$. Transmission losses still count. For $G=\operatorname{diag}(1,\epsilon)$ instead, take the [90E inputs](dimroute.md#a-failure-when-the-counter-sees-more-of-the-pulse) $(1,1)$ and $(e^{7\pi i/8},e^{3\pi i/8})$ before the filter. Require powers of at least $(1/4,\epsilon^2/4)$ in the two windows at each detector. The second window scales out for every $\epsilon>0$. The four full settings still fail while $t=0.40$ always works. The squared overlap is $(1+\epsilon^4)/(1+\epsilon^2)^2$. The thresholds here vary with the filter. This defeats a guarantee uniform over responses. It does not predict that a particular fixed instrument sees arbitrarily faint light. The zero-transmission row keeps a positive second threshold.

Check relative phases with repeatable injected fields and differences of powers at phases $0,\pi/2,\pi,3\pi/2$ separately in each bin. For fluctuating inputs a constraint on the admitted fields or on the number of physical response bins is needed. An ensemble fringe cannot certify every history. With phase error at most $\Delta$ and power error per output at most $ea$ at each setting, a sufficient margin is
$$
1-t-2e-\sqrt{\cos^2(\max(0,R-\Delta))+t^2}\ge0 .
$$
For $\Delta=0.01$ and $e=0.005$, the margins are 0.01377 and 0.02588 for the two registered designs. These are specifications **relative to the local power**, demanding in a nearly dark window.

## Readout, failure test and replay

Keep every trigger in a common gate, with recovery before the next choice. Use one incident photon per arm, efficiency 0.70 including common losses, independent dark probability 0.0001 per gate and the [ordinary two-photon calculation](dimroute.md#quantum-comparator-and-how-to-count). A balanced mixer splits a pair with probability $(1-w)/2$ for squared overlap $w$. The direct route separates the pair before attenuation. [All four count outcomes](pulsearcs-records.csv) include losses. The incident pair and efficiency are forecast assumptions. Measure source number statistics including empties and higher occupations, delays, shape, recovery, switch leakage and missed triggers independently as in [90E](dimroute.md#reproduction-and-decision).

Use uniform choices, scoring $Y=+1$ for a direct double, $-1$ for a mixed double and zero otherwise. Allow conditional upward score bias 0.00005 including lost records. Reject this classical comparison if the running product of $(1+Y/2)/(1+0.00005/2)$ reaches 200. Its conditional multiplier has expectation at most one under the null. This spends at most 0.005 per design, 0.01 for these two together. For independent forecast trials, condition on the binomial number of positive scores and sum the conditional negative-count binomial tail for reaching 200 at the endpoint.

| Full settings, arcs, half-width | Direct fraction | Triggers | Mean score, matched | Power, matched | Power, $w=0.99$ |
|---|---:|---:|---:|---:|---:|
| 4, 1, 0.025 | 0.40 | 2,000 | 0.015615 | 0.99979 | 0.95724 |
| 7, 2, 0.020 | 0.15 | 30,000 | 0.001301 | 0.99959 | below $4\times10^{-10}$ |

Run **python3 -B LocalExchange/pulsearcs.py** in the [pinned environment](README.md#replay), seed 90006. Exhaustive small coverings on the half-grid agree with the formula, including the reserved 17-setting case. For a given group its shortest covering arc has endpoints on grid points and hence a half-grid center. Direct complex mixing checked 80 random pulses at each of 72 parameter combinations and 500 error trials per design, tolerance $10^{-9}$. The limiting examples fail as predicted at 0.0001 above the cap. These are deterministic geometry checks and synthetic forecasts.

**Decision.** A temporal constraint rescues the comparison at a price. A high average overlap cannot supply that constraint. No click mechanism or action quantum follows from the phase coverage argument.
