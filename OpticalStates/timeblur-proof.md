# 59M · A response criterion for converting a cumulative test into a joint one

[Reader](timeblur.md) · [Checks](timeblur-check.md) · [Literature and protocol](timeblur-protocol.md)

### Measured quantities

Use [59L](firstlabel-proof.md) on a fixed duration $L$. Finite tick schedules suffice, with constant continuation between ticks. Alternatively use bounded right-continuous martingales with the usual stopping assumptions. The joint subprobability measures of first declarations are $\mu_i$, total measure $\mu=\sum_i\mu_i$ of mass $q$. Compare with the same times labeled independently with $p_i=1/m$. Both have the same no-declaration atom. With delay law $K$ independent of time, path and history, the discrepancy is
$$
V_K=\tfrac12\sum_i\|K*(\mu_i-p_i\mu)\|_{\rm var}.
$$
The norm here is total absolute mass. Before any delay this is at most $q(1-1/m)$ by convexity over conditional label probabilities.

Use the first-label audit error $e_A$ and the joint intact miss probability $e_U(t)$ with survival $s_t$. Put $A=\int_0^L\sqrt{s_t e_U(t)}\,dt$ and $b=\sqrt{s_L e_U(L)}$. Thus $A$ has units of time and $b$ is dimensionless. A uniform delay on $[0,h]$ obeys
$$
V_K\le e_A+b+2A/h .
$$
Replace the declared vertex by the posterior at declaration. The resulting path measures $\nu_i$ still sum to $\mu$ and the cost in total variation after any clock is at most $e_A$. By the stopped mean argument of 59L the signed cumulative vector $F_i(t)=\nu_i([0,t])-p_i\mu([0,t])$ obeys $\frac12\sum|F_i(t)|\le\sqrt{s_t e_U(t)}$. Continue by zero to the left and by its terminal value to the right. The delayed signed densities are $(F_i(t)-F_i(t-h))/h$. Splitting off $F_i(L)1_{t>L}$ costs at most $b$. Integrating the two remaining copies gives $2A/h$. Dropping the terminal term without a terminal check could hide a last-instant error. A translated box has the same bound.

### Exactly which fixed response laws work universally?

Assume the horizon, $m$ and $0<q<1$ are fixed. Let $e_A,b,A$ tend to zero. Every response with a Lebesgue density forces $V_K\to0$. Approximate that density in $L^1$ by a finite sum of nonnegative constant boxes, then use the bound on each box. Approximation error costs at most $q(1-1/m)$ times the density error. Equivalently a density of bounded variation costs at most $e_A+b+A\,{\rm Var}(K)$ by integrating the compact cumulative remainder against its distributional derivative.

More precisely, if the singular part of the delay law has mass $r$, the largest attainable limiting discrepancy is
$$
r q (1-1/m).
$$
The upper limit follows by decomposing the response and using contraction on the singular part. For the converse take the cycling example of 59L with $n$ a multiple of $m$ and tick spacing chosen between $L/(n+1)$ and $L/n$. If the singular part is concentrated on a Lebesgue null set $N$, almost every translate of $N$ has zero singular probability by Tonelli. Avoid those exceptional shifts for **all nonzero integer multiples** of the selected spacing. The finitely many shifted singular measures from different ticks are now mutually singular, also singular to the continuous-density contribution. On that part the actual tick, and therefore its label, is perfectly recoverable. The end of every whole cycle leaves balanced survivors. The earlier audit errors still vanish. This proves necessity, including singular continuous response laws, in the ideal real-number readout model.

### Limits

A changing kernel of width one tick can preserve the full discrepancy. Path-dependent fixed delays can even create it from a common time with independent labels. Recovering the underlying source from blurred data is an inverse problem, distinct from distinguishability per launch. There is no assumption of a second time coordinate or propagation effect.
