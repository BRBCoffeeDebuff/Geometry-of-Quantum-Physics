# A pooled optical estimate independent of receiver count

[Reader](randomgroups.md) · [Literature](randomgroups-protocol.md) · [Independent tests](randomgroups-check.md)

## Device

Use the conserved moving storage of [46T](movingmean-proof.md), now on $d\ge2$ named paths. In each conserved sector of total $\lambda=H/E$, the nonnegative fractions $X_l(u)$ at normalized time $u$ are jointly commuting at that time in the undisturbed interaction picture and sum to at most $I$. The remainder is spill. There is no commutation requirement between times. Fix the capture and recovery isometries $V,W$ including all unobserved records. Require no side channel from the choice of test to either map. On path $j$, let $v$ be a normalized sector component of $V|j\rangle$ and $\bar X_l=\int\langle v|X_l(u)|v\rangle du$. For uniform $j$ and its sector weights put
$$
 \mathbb E\lambda\le1+\delta,\quad D=\mathbb E|\lambda-1|,\quad
 M=\mathbb E[\lambda(1-\bar X_j)].
$$
Take $\delta\ge0$. The cap is for the whole ensemble. No individual pair cap is required.

Uniformly choose a subset $S$ of size $a$, $1\le a<d$. Choose $j$ uniformly inside and $k$ uniformly outside, independently given $S$. Select one of three settings uniformly, the identity, a phase on $S$ or a phase on its complement. In a sector the shift on $S$ has generator $iq\lambda\sum_{l\in S}X_l(u)$ with $q=\pi/2$. The target optical operation gives $i$ to each selected path and 1 to the others. Independently choose one of the four inputs
$$
 |j\rangle,\quad |k\rangle,\quad (|j\rangle+|k\rangle)/\sqrt2,\quad (|j\rangle-|k\rangle)/\sqrt2
$$
with equal probability. Test projection onto its target and count every loss as failure. Write $p$ for the single overall failure probability, $R=\sqrt{1+(q-1)^2}$, $\sigma=d/[2(d-1)]$ and $L=q\delta+6R\sqrt p$.

**Claim.** For all subset sizes,
$$
 \boxed{q\eta\sigma M\le L,\quad
 qD\le2\sqrt{2L/(q-1)}+400L+6R\sqrt p} \tag{1}
$$
where $\eta=.005$ with motion. The first bound improves to $\eta=1/\pi$ for stationary storage. At $\delta=p=0$ every path stores exactly the target on its own receiver almost everywhere. The quantitative conclusion is an average. No uniform per-label error bound independent of $d$ follows, since one faulty label can be rarely sampled.

## Why the averaging works

For a fixed partition and pair, let $p_0,p_S,p_C$ be the conditional failure probabilities, averaged over the four inputs. The corresponding Choi failure $e_i$ on the two-dimensional input obeys $e_i\le2p_i$ by [the two-basis inequality](arcaddress-proof.md). It holds also for leakage out of the pair by using the target projections within the larger output. The two group shifts are precisely the two interventions in 46T. The [two-column overlap estimate](selfreference-proof.md) gives $r_i=2(\sqrt{e_0}+\sqrt{e_i})$ for $i=S,C$. Therefore, with the outer expectation over pairs and partitions,
$$
 \mathbb E[(r_S+r_C)/2]\le
 \sqrt2\,\mathbb E[2\sqrt{p_0}+\sqrt{p_S}+\sqrt{p_C}]\le6\sqrt p.
$$
The last step uses Cauchy–Schwarz and $\mathbb E(p_0+p_S+p_C)=3p$.

In the proof of [46T, §§2–4](movingmean-proof.md), the sector gap $q\lambda-G$ is nonnegative and at least $.005q\lambda(1-m)$ where $m$ is the time-averaged fraction held in the correct group. On the two labels with equal weights the expectation of $G$ differs from $q$ by at most $R(r_S+r_C)/2$. Average these inequalities *before* inserting the mean bound. The selected label, given equal weight on $j$ and $k$, is uniform unconditionally. Thus the mean gap is at most $L$, and the same positive-tail argument of 46T §4 gives the second inequality in (1). For stationary storage the [46S supporting inequality](selfreference-proof.md) instead charges $1/\pi$ times all wrong-group energy and the full spill. This too is linear before taking the outer average.

Given a particular selected label, the chance that it was on the $S$ side is one half even when $a=1$. Every other specific receiver is across the cut with conditional probability
$$
 \tfrac12\,\frac{d-a}{d-1}+\tfrac12\,\frac a{d-1}=\sigma.
$$
All spill is wrong for either side. With $B$ the average spill in target units this gives $\mathbb E[\lambda(1-m)]=\sigma(M-B)+B\ge\sigma M$. This proves (1). The geometry is a distribution of cuts weighted by the tested pair. For contrast, sampling a uniformly chosen label independently of the cut gives $2a(d-a)/[d(d-1)]$ for a distinct receiver. That is the usual [Plotkin pair count](randomgroups-protocol.md). A singleton with this independent sampling loses sensitivity as $2/d$. Reweighting the input is essential.

## Directly addressed switch

For comparison use the coherent reference in [46Z](phasewitness-proof.md), with the single generator $iq\lambda X_j$ chosen for the actual basis input $j$. In its proof use one curve, $a=q$ and $L_j=1-\bar X_j$. The bound on the angular error is $q[1-\lambda+\kappa\lambda L_j]_+$ with $\kappa=1-1/\sqrt3$. There is no row average. Jensen gives
$$
 p_{\rm clock}\ge\sin^2\left(\tfrac q2\max\{0,(D-\delta)/2,\kappa M-\delta\}\right).
$$
The selected body now depends on the prepared label. This costs $d$ possible settings, verified coherent control and independent knowledge of the coupling. The optical construction needs either $d$ singleton masks and their complements, or up to $\binom d a$ drawn partitions with complementary shifts, plus a baseline and selectable pair preparation and projection.

## Two limits

If $W$ can read the mask, store just a degenerate tag at zero energy for each label. The decoder can unitarily apply the selected target diagonal to the tag, coherently recover the optical label with its own energy supply, and pass every comparison. This violates the common decoder premise. Even with a common decoder the [example in 46S §4](selfreference-proof.md) at $d=2$ retains order $p^{1/4}$ in the total error for small amplitude variation. There is no universal inference linear in $p$ here.
