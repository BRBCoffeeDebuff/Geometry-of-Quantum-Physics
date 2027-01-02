# Two marginals, a common target and the cost of small phase differences

[Reader](darkclock.md) · [Checks](darkclock-check.md) · [Literature and protocol](darkclock-protocol.md)

Write $r=\langle\Pi\rangle$ for the [relative weight](spinread-proof.md) and $h=\Pr(|S-2|<d)$ for the common order. Their projectors commute. Thus the joint weight in [52S](clockwindow-proof.md) obeys $w\ge r+h-1$, with no independence assumption on the two properties. If $w\le.9$, at least one marginal is at most .95. Reject only when **both** marginal tests reject. The rejection probability under the union null is bounded by the larger component size, since at least one null is true. No further search over thresholds is included.

For the relative reading $P_+=1/2+r/3$. For the common reading apply the phase against bypass without the relative mixer. With $\Delta=S-2$ a spectral value, each conditional dark probability is $\sin^2(s\Delta/2)$. This is the [usual single phase verification step](darkclock-protocol.md). Under [52T sampling](shortclock-proof.md) and $a=Ld$ it averages to at least $(1-\mathrm{sech}\,a)/2$ for every $|\Delta|\ge d$, and exactly zero at the center. Consequently
$$P_{\rm dark}\ge(1-h)(1-\mathrm{sech}\,a)/2.$$
This remains valid for spectral coherences since only functions of $S$ enter the common expectation.

## Independent cost bound for the common clock alone

Suppose a fresh source can only act through one controlled common phase on the query qubit per trial. The duration parameter $0\le s\le L$ may be chosen classically and adaptively. Arbitrary reference memories, processing and measurements are allowed. Discard the source after the query. Contrast the exact center with an independent mixture of weight $1-\epsilon$ there and weights $\epsilon/2$ at each boundary $\pm d$ in mismatch. No side information or direct measurement of the source is available.

After compensation the ideal channel is identity. Averaging the two phase directions cancels the odd part. Even entangled with a memory, the channel is exactly
$$\rho\mapsto (1-q_s)\rho+q_s Z\rho Z,\qquad q_s=\epsilon\sin^2(sd/2),$$
where $Z$ acts only on the query. For $a\le\pi$ the flip probability is at most $q_*=\epsilon\sin^2(a/2)$. Each channel contains the identity channel with weight at least $1-q_*$. Therefore a fixed $M$-query protocol under this alternative contains the entire ideal transcript law with weight at least $(1-q_*)^M$, including adaptive records. If the probability of accepting a good source is at least $\gamma$ at the ideal center and at most $\alpha$ on the contaminated source, then
$$M\ge\frac{\log(\gamma/\alpha)}{-\log(1-q_*)}.$$
On the other hand, require zero failures in ideal hardware, with the random clock above. The sufficient count is
$$\left\lceil\frac{\log(1/\alpha)}{-\log(1-\epsilon(1-\mathrm{sech}\,a)/2)}\right\rceil.$$
At $\gamma=1$ the bounds agree to leading order $4\log(1/\alpha)/(\epsilon a^2)$ as $a\to0$. This conclusion concerns the common clock under the stated oracle restriction. Coherent repeated uses of one source, other source observables, or a superposition of interrogation times require a separate analysis. In the combined mean the centered rate is $5/6$ with positive variance and the least favorable change is order $a^2$, giving an order $a^{-4}$ trial cost for that mean at fixed nontrivial size and power by the binomial normal limit.
