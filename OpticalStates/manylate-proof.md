# 58P · A sharp minimum from neighboring pairs

[Reader](manylate.md) · [Checks](manylate-check.md) · [Literature and protocol](manylate-protocol.md)

Start at $Z_0=p\in[0,1]$. At stages $t=0,\ldots,n$, report a finite label $I_t$ with probabilities $a_t(i)+Z_t[b_t(i)-a_t(i)]$ conditional on the preceding reports and present amount. The distinct endpoint laws $a_t,b_t$ are fixed in advance. Allow arbitrary causal changes within $[0,1]$. Write $c_t=\mathrm{TV}(a_t,b_t)>0$. The comparator first draws a Bernoulli occupation with mean $p$, then draws all reports independently at that endpoint. This is the likelihood product from diagonal quantum probes on a single excitation, with zero intervening mixing.

If just the adjacent tables match, the expected cumulative change through the start of report $n$ obeys

$$
C_n=\sum_{t<n}E|Z_{t+1}-Z_t|
\ \ge\ 2p(1-p)\left[1-\prod_{t<n}(1-c_t)\right].
$$

Equality is attainable for the **entire** record. This is a variation of normalized action, with no asserted conversion to energy expenditure.

### Lower bound

The marginals give $E Z_t=p$. Write $a,b$ for the current laws. For each current answer $i$ the next report has two linearly independent endpoint probability vectors. Its joint row with $i$ therefore fixes

$$
E[1_{I_t=i}Z_{t+1}]=p b(i).
$$

Subtract $E[1_{I_t=i}Z_t]=a(i)p+[b(i)-a(i)]E Z_t^2$. Taking absolute differences and summing gives

$$
C_{t+1}-C_t\ge 2c_t E[Z_t(1-Z_t)].
$$

Let $D=Z_t-p$. Positive and negative parts have equal mean. Since $D^2\le(1-p)D_++pD_-$, variance is at most $E|D|/2\le C_t/2$. Thus $C_{t+1}\ge(1-c_t)C_t+2c_t p(1-p)$. Iterate from zero. Neither a grid nor a martingale for the physical amount was assumed.

### Attainment

Keep established endpoints unchanged. On unresolved mass at $p$, allocate for each label $i$

|Next amount|Joint probability for that label and amount|
|---|---|
|$0$|$(1-p)[a(i)-b(i)]_+$|
|$p$|$\min(a(i),b(i))$|
|$1$|$p[b(i)-a(i)]_+$|

Draw the label first from its prescribed row sum and then sample the amount conditionally. Each outgoing unit of mass at $z$ represents weights $(1-z,z)$ on the binary alternatives. For any given label these two weights summed over outgoing states are precisely the incoming weights multiplied by $a(i),b(i)$ respectively. Induction proves equality of every word probability. The unresolved fraction multiplies by $1-c_t$ each time and the mean movement per unresolved trial is $2c_t p(1-p)$. Stop changing the store before the last report. No future labels are needed.

With $0<c_t<1$ equality requires $Z_t\in\{0,p,1\}$ for $0<t<n$ by equality in the variance bound and persistence of any earlier strict inequality. No reversals are possible through those times. The final change need not land at an endpoint. With only two reports [58O](twolate-proof.md) has a continuous alternative. A blind final meter destroys identifiability of the last change. An initially random endpoint needs no change at all.

### A score robust to imperfect tables

At $p=1/2$ with identical symmetric probes, let $S_t=2I_t-1$, $E[S_t\mid Z_t,\text{past}]=c(2Z_t-1)$ and $g_t=P(S_t=S_{t+1})$. Direct conditioning gives

$$
g_t-\tfrac12=\tfrac12 c^2 E(2Z_t-1)^2+cE[S_t(Z_{t+1}-Z_t)]\le c^2 C_t+c(C_{t+1}-C_t).
$$

This uses $(2Z_t-1)^2\le2|Z_t-1/2|$, with no marginal constraint. Iterating gives $C_n\ge\sum_{t<n}(1-c)^{n-1-t}(g_t-1/2)/c$. Score complete records with these weights. Cross talk can invalidate the conditional response.
