# From two spectral tests to all time gates

[Reader](switchgate.md) · [Checks](switchgate-check.md) · [Literature and protocol](switchgate-protocol.md)

### Statement

Use the [53M domain and witness](onehump-proof.md) at $p=B=1/2$. For any measurable $0\le g\le1$, compare $S_g=\int gq\,dm$ between any feasible column of cost within $\epsilon$ of the minimum and the certified trial. This includes the exact minimizer at $\epsilon=0$. Write $L,U$ for the exact witness bounds before final decimal rounding and $d=U-L$. Write $P_Y$ for the trial transfer. A simultaneous bound on the absolute difference for all such gates is
$$
\max\left\{P_Y-\tfrac12,\min\left(\frac{d+\epsilon}{\nu},\frac{\epsilon}{2L}\right)\right\}
+\frac{\sqrt{d+\epsilon}+\sqrt d}{\sqrt{1.12}+\sqrt{.766243988}}. \tag{1}
$$
At zero excess this is at most .012909538. It controls fractions relative to the entire pulse, including gates where little is accepted. It gives no comparable relative accuracy on a tiny window.

### Two positive quadratic forms

Contract to two real components as in 53M, keeping $q$. Denote the unknown pair by $X$, the trial by $Y$. For path $t=0$ (straight) or $t=1$ (redirected), put
$$H_t(w)=E(w)+\lambda D(w)-\int(V+t\nu+c)|w|^2dm.$$
Both are nonnegative on the corresponding scalar domains by 53M. On the **mean-zero** subspace they dominate $g_t\|w\|^2$, where $g_0=1.12$ and $g_1=g_0-\nu$. This requires only one extra matrix check. In the unpinned $t=0$ test remove mode zero and replace $c$ by $c+1.12$ in the low **and high** blocks. The same rational tail estimate without the rank-one term and 48 positive leading minors prove the bound. Restricting to the pinned domain and subtracting $\nu$ gives the second bound. The constants concern the second eigenvalue relative to a certified floor. No lowest eigenvector is needed.

By unit length the sum $h_X=\sum H_t(X_t)$ obeys
$$h_X+\lambda(B^2-D(X))+\nu(P_X-p)=E(X)-L\le d+\epsilon,$$
and likewise $h_Y\le d$. Also, mixing $q_X$ with zero to reduce transfer to $p$ multiplies its cost by at most $p/P_X$. Thus $M\le(p/P_X)(M+\epsilon)$, or $P_X-p\le\epsilon/(2L)$. Both transfers are below one by continuity at the pin. Both are at least one half.

### Compare one component at a time

For normalized scalar amplitudes $u,v$ in one domain, let $\rho=|\langle u,v\rangle|$. Take a nontrivial linear combination $au+bv$ of zero mean, with $\max(|a|,|b|)=1$. Projecting off the other vector gives norm at least $\sqrt{1-\rho^2}$. The seminorm triangle inequality implies
$$\sqrt{g_t}\sqrt{1-\rho^2}\le\sqrt{H_t(u)}+\sqrt{H_t(v)}.$$
The difference of normalized gated intensities is at most $\frac12\int||u|^2-|v|^2|dm\le\sqrt{1-\rho^2}$ by factoring the difference and Cauchy–Schwarz. This is the classical overlap inequality in the [screen](switchgate-protocol.md).

Let $r_t$ be the smaller of the two squared norms of component $t$. Restoring the masses costs at most $|P_X-P_Y|$ plus $r_t$ times the normalized difference. The two path gate differences have opposite signs and equal magnitudes since both pairs have unit length pointwise. Therefore, with $A=(|S_g(X)-S_g(Y)|-|P_X-P_Y|)_+$, both inequalities hold at once,
$$A\sqrt{g_t/r_t}\le\sqrt{H_t(X_t)}+\sqrt{H_t(Y_t)}.$$
Take the Euclidean norm over $t$. Since $\sum r_t\le1$, Cauchy–Schwarz bounds the left side below by $A(\sqrt{g_0}+\sqrt{g_1})$. The triangle inequality bounds the right by $\sqrt{h_X}+\sqrt{h_Y}$. This gives (1).

### A specific gate and counterexamples

Set $g=\sin^2(\theta/2)$. For the **polynomial approximation only**, the redirected amplitude has real even Fourier coefficients $b_k$ after dividing the integer numerators by $10^9$. Its gate integral equals $(\sum b_k^2-\sum b_k b_{k+1})/2$. Allow $(2+u)u$ for the [Taylor remainder](onehump-proof.md) and apply (1). Replace the minus sign with a plus for the complementary gate. The [exact verifier](switchgate_exact.py) uses rational arithmetic for the proof, rounding radicals with integer square roots.

A slower pinned competitor uses $f=\arctan(\sqrt3\sin(\theta/2))$ for $0\le\theta\le2\pi$. Here $q=3g/(1+3g)$. The tangent substitution gives $\int(1+ag)^{-1}dm=(1+a)^{-1/2}$. This gives $P=1/2$, $S_g=1/2-P/3=1/3$. Differentiating the integral gives $D=(3/4)\int(1-g)/(1+3g)^2\,dm=3/16$. Thus a legal, slower switch with the same total lies outside the optimal interval. Even speed saturation does not suffice. Taking $f=\min(\theta,2\pi-\theta)/2$ gives $q=g,\ D=1/4,\ S_g=3/8$. Removing the pin permits a constant half splitter with $S_g=1/4$ at zero cost.
