# 58Q · The sharp cost of preserving contrast at a fork

[Reader](latefringe.md) · [Checks](latefringe-check.md) · [Literature and protocol](latefringe-protocol.md)

Use the model of [58P](manylate-proof.md) with three symmetric binary probes, $P(+|z)=(1-c)/2+cz$, $0<c<1$, and $Z_0=1/2$. Exact adjacent tables are those of an unknown fair endpoint. Let $A=E(|Z_1-1/2|+|Z_2-Z_1|)$ on continued runs. After report zero, an independent switch can instead send the same state to an ideal balanced mixer. The two physical intensities sum to one on every run. No arm can draw on another coherent store at the mixer. Thus the magnitude of the fixed-phase difference in one output obeys

$$
V\le E\sqrt{1-U^2},\qquad U=|2Z_1-1|.
$$

This also covers incoherent mixtures by the triangle inequality. Let $m=E U$ and $k=E U^2/m$. The single-step bound of 58P at the first and second steps gives

$$
m\ge c,\qquad A\ge m/2+c(1-mk)/2.
$$

By concavity $V\le\sqrt{1-c^2}$. To sharpen the cost use $h(u)=u/(1+\sqrt{1-u^2})$ with $h(0)=0$. Its derivative is $1/[\sqrt{1-u^2}(1+\sqrt{1-u^2})]$, increasing on the open interval. Weight each run by $U/m$ and apply Jensen's inequality,

$$
1-V\ge E[U h(U)]\ge m h(k).
$$

For a required contrast at least $v\in[0,\sqrt{1-c^2}]$, put $r=\min(1,(1-v)/c)$, $K=2r/(1+r^2)$. Then $c\le K\le1$ and $k\le K$. Since $1-cK>0$,

$$
\boxed{A_{\min}=c-\tfrac12 c^2 K.}
$$

### Why equality is possible

Given first sign $s=\pm1$, stay at half with probability $1-c/K$, otherwise take $Z_1=(1+sK)/2$. The hidden coin has no advance information about the fork. The conditional mean is $(1+sc)/2$, the required posterior of a fair binary occupation. For the second report use the prescribed calibration and set $Z_2$ to the binary posterior computed with prior $Z_1$. The conditional law of the last two reports is affine in this prior. Thus averaging over the coin gives the exact three-report law. Each move attains its lower bound. Aligned phases give $1-c h(K)$ contrast. A smaller required value than $1-c$ is already covered.

At the upper contrast, strict concavity forces $U=c$ almost surely and alignment of the displacement with the first sign follows from the conditional means. The last move has no phase check. The prediction $\sqrt{1-c^2}$ for the ideal quantum instrument comes from multiplying amplitudes by square roots of likelihoods. A fully dephasing instrument preserves the entire label law and loses this contrast.

### A finite-error inequality

For measured agreements $g_0,g_1$ and a certified lower contrast $v$, the score identity in 58P gives $m\ge m_0=\max(0,2(g_0-1/2)/c)$ and $A\ge (g_1-1/2)/c+m(1-ck)/2$. Replace $c$ by $m_0$ only in the denominator defining $r$ and use $m_0$ in place of $m$ in this last bound. If $m_0=0$, use $K=1$. These are lower limits under exact meter calibration. Use lower confidence limits and validated systematic allowances before applying them.
