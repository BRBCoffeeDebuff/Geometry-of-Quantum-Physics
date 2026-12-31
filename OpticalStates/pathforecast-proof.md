# 58Y · From conditional path variance to an action bound

[Reader](pathforecast.md) · [Checks](pathforecast-check.md) · [Literature and protocol](pathforecast-protocol.md)

### What the path-only description means

Use the reference sign law and notation in [58X](signedhistory-proof.md). At prefix $h=S_{<i}$ let $p=P_i$, $s=p(1-p)$, and let the sealed register contain $M_i\in[0,1]$ with conditional mean $p$. Make a **specific assumption about future readout**. Given $h,M_i$, every string of subsequent signs starting at $i$ has the two endpoint product laws mixed in proportions $1-M_i,M_i$. This follows for fresh diagonal quantum probes with no path mixing when the register gives the correct conditional occupation probability. A side channel to the probe electronics need not satisfy it.

For the phase test on the same preparation, require a two-mode state whose diagonal after reading the register is $(1-M_i,M_i)$. Positivity of its density matrix bounds the signed fringe in that group by $2\sqrt{M_i(1-M_i)}$ in magnitude. The same bound holds for a normalized two-arm classical wave. Let $V_i(h)$ be the fringe averaged over the register. Then

$$
\left[\frac{V_i(h)}{2\sqrt s}\right]^2
\le \frac{E[M_i(1-M_i)\mid h]}s
=1-\frac{\operatorname{Var}(M_i\mid h)}s.
$$

This is the usual mean-square complementarity inequality in [the prior screen](pathforecast-protocol.md). At one prefix it is sharp. For desired ratio $a\in[0,1]$ take the two possible values $z,1-z$ with $z(1-z)=sa^2$, choosing their weights to average to $p$. Both give the same visibility with aligned positive amplitudes. An ordinary diagonal meter realizes this by dividing their joint probabilities with occupation by the respective prior occupation weights and taking square roots as Kraus diagonals. At the coincident root use just one value.

### How much advance information that permits

Write $d_{ij}=\operatorname{Var}(P_j\mid h)$ for $j>i$. Conditional expectation of $P_j-p$ given $h,M_i$ is affine in $M_i$ by the two-product mixture. It vanishes at $p$. To find the slope use a binary latent occupation $D$ of prior $p$. Since $P_j=E[D\mid S_{<j}]$ in this likelihood calculation, $\operatorname{Cov}(P_j,D\mid h)=d_{ij}$. The slope is therefore $d_{ij}/s$. Thus

$$
E[(P_j-p)(M_i-p)\mid h]=d_{ij}\operatorname{Var}(M_i\mid h)/s .
$$

Define $w_i(h)=\sum_{j>i}d_{ij}/[\pi(j-i+1)^2]$, $B=\sum_i E w_i$ and

$$
A=\frac1B\sum_i E\left[w_i(h)\frac{V_i(h)}{2\sqrt s}\right].
$$

$B$ is exactly the reference score of 58X. The prediction identity there yields, for the signed score $G$,

$$
\frac GB=\frac1B\sum_i E\left[w_i\frac{E[M_i(1-M_i)\mid h]}s\right]\ge A^2,\qquad
\frac{E\mathcal A}{H^2}\ge B A^4 .
$$

The last two inequalities use weighted Jensen and the signed-wave projection of 58X respectively. This result assumes no direct access to future instrument noise. It supplies a lower bound even if the written register contains real path information. If $s=0$ all its weights are zero and it can be omitted. We claim sharpness of the single-prefix step, without claiming simultaneous attainability of all local equality cases along a trajectory.

### The counterexample and a measurement recipe

In the complete-list controller of [58V](freshnoise-proof.md), given the prefix, $M_i$ for $i>0$ is the updated probability using the $n-i-1$ later signs, omitting the present one. The conditional mean fringe scales by $\gamma^{n-i-1}$ from the product of square-root likelihoods. At $i=0$ the ratio is one by the fixed start. Thus $A$ stays at least $e^{-\lambda}$, whereas $G/B\to0$ by 58X. The controller meets calibration for the next label. The other future labels are correlated with its earlier record beyond the path.

To estimate $A$ without grouping launches by rare histories, compute $w_i(h)$ from the known response likelihoods. A single update from share $p$ contributes variance $4c^2s^2/[1-c^2(2p-1)^2]\le c^2s$. Remaining variance decreases in expectation, so $d_{ij}\le(j-i)c^2s$. Therefore $w_i/(2\sqrt s)\le b_i=\sum_{j>i}(j-i)c^2/[4\pi(j-i+1)^2]$. Draw index $i$ with probability $b_i/\sum b_k$ independently of the device. Multiply the signed output contrast from this run by $w_i/(2\sqrt s)$ and divide by the index probability and by $B$. The mean is $A$ and the magnitude is at most $\sum b_k/B$. The comparison still assumes the reference marginal sign law and calibrated interference.
