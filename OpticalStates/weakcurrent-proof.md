# 58R · A finite record inequality for arbitrary hidden trajectories

[Reader](weakcurrent.md) · [Checks](weakcurrent-check.md) · [Literature and protocol](weakcurrent-protocol.md)

Take [58Q's binary calibration](latefringe-proof.md) on $n+1$ probes, with $n$ movements over fixed duration $D$. Write $X_t=2Z_t-1$, $S_t=\pm1$ and $E[S_t\mid Z_t,\text{earlier signs}]=c X_t$. The full-record group provides

$$
R=\frac1n\sum_{t=0}^{n-1}E[S_t S_{t+1}].
$$

On separate launches choose a uniform index $t=0,\ldots,n-1$ hidden until the switch immediately before probe $t$. Recombine in place of probing. The two opposite mixer phases give a signed mean difference $V$ at one output. Assume the switch sees the same normalized two-arm state up to that instant. Arbitrary past memory and internal phase errors are allowed. Then

$$
|V|\le\frac1n\sum_{t<n}E\sqrt{1-X_t^2}\le\sqrt{1-\frac1n\sum_{t<n}E X_t^2}.
$$

In the entirely monitored group,

$$
E[S_tS_{t+1}]=c^2 E X_t^2+cE[S_t(X_{t+1}-X_t)].
$$

Hence the cumulative absolute movement satisfies

$$
\boxed{A_n=\sum_{t<n} E|Z_{t+1}-Z_t|\ge\frac n{2c}[R-c^2(1-V^2)]_+.}
$$

If the store has physical load $L$ and exchange current $I$, the mean integrated absolute current is at least $L A_n$, including under continuous paths between reports. This prices changes in one arm. It does not charge for both arms separately. A hidden local source or an unpriced relabeling need not obey this current comparison.

### Ordinary predictions and scaling

Take one balanced excitation, with each outcome multiplying each component by its positive square-root likelihood. In the likelihood product conditioned on either fixed occupation the sign mean is $\pm c$, so $R=c^2$. Summing outcomes multiplies coherence by $\gamma=\sqrt{1-c^2}$ per probe. With $\lambda>0$ fixed choose $\gamma=e^{-\lambda/n}$. The final check just before the last probe gives $e^{-\lambda}$ and the uniform check gives

$$
V=\frac{1-e^{-\lambda}}{n(1-e^{-\lambda/n})}.
$$

Thus $A_n\ge nc V^2/2$ grows at least as $\sqrt n$ with coefficient tending to $\sqrt{\lambda/2}\,[(1-e^{-\lambda})/\lambda]^2$ after division by $\sqrt n$. This excludes any fixed bound on **mean** absolute physical current over the same duration as $n$ grows. The proof only needs the two scores. It permits a fixed contrast deficit if the remaining contrast stays positive and the correlation error is sufficiently small on the $1/n$ scale.

The order is attainable. Move to the posterior $P_t$ for occupation given the first $t$ signs, keeping phases aligned. The mean change on the next step is $2c E[P_t(1-P_t)]\le c/2$. A useful independent limit follows by writing $K_t$ for the sign sum under a fair random walk and $u=\operatorname{atanh}c$. The physical record likelihood relative to the fair walk is $\gamma^t\cosh(uK_t)$ and the posterior is $(1+\tanh(uK_t))/2$. Consequently

$$
\frac{A_n^{\rm post}}{\sqrt n}
=\frac c{2\sqrt n}\sum_{t<n}\gamma^t E_{\rm fair}\operatorname{sech}(uK_t)
\longrightarrow
\sqrt{\lambda/2}\int_0^1e^{-\lambda s}E\operatorname{sech}(\sqrt{2\lambda s}\,G)\,ds
$$

for standard normal $G$. Use the central limit theorem at $t=\lfloor ns\rfloor$ and bounded convergence on the unit interval. No optimal coefficient for the two-score problem is claimed.

### Failed shortcut

A known check at the end alone permits the [one-jump rule](manylate-proof.md) until then. Just before that fork replace the current amount by the posterior based on all $n$ labels and align phases. This costs at most one extra unit and gives both the correct phase test and next-label probability even conditional on the entire prefix. A fixed number of known checks can be handled segment by segment. At each checkpoint restart the jump process from the current posterior. Charging only movement permits such a reset. An unknown time drawn from a growing set changes the prediction.
