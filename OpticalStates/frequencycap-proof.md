# 59O · A sharp fourth-root dependence under a spectral second moment

[Reader](frequencycap.md) · [Checks](frequencycap-check.md) · [Literature and protocol](frequencycap-protocol.md)

### Conditional theorem

Take the [59N apparatus](rotatingdrive-proof.md) with real fields in $H^1_0(0,L)$, energy $E=\sum\int v_i^2>0$ and $\Omega^2=\sum\int |v_i'|^2/E$. Paths are uniform, declarations exact. Put $\lambda_i=v_i^2/E_*$, $s_i=\exp(-\int_0^t\lambda_i)$ and $g_i=\lambda_i s_i$. Define $\bar g$ by averaging over paths, $f_i=(g_i-\bar g)/m$ extended by zero. Use the [59M notation](timeblur-proof.md) $V=\frac12\sum\|f_i\|_1$, $\eta=L^{-1}\int e_U(t)\,dt$, $A=\int\sqrt{s_t e_U(t)}\,dt\le L\sqrt\eta$, $b=\sqrt{s_L e_U(L)}$ with $s_t$ overall survival.

As $g_i'=s_i(\lambda_i'-\lambda_i^2)$, its positive part is bounded by the positive part of $\lambda_i'$. Both functions vanish at the endpoints so both derivative integrals vanish. Thus
$$
B=\tfrac12\sum\|f_i'\|_1 \le \tfrac1m\sum\|g_i'\|_1
\le \tfrac1m\sum\|\lambda_i'\|_1\le 2 E\Omega/(mE_*).
$$
The last step uses Cauchy–Schwarz. Average mathematically over translations in $[-h,h]$. By 59M the smoothed discrepancy is at most $b+A/h$. Translation through $u$ costs at most $B|u|$ by integrating the derivative. Consequently
$$
V\le b+\inf_{h>0}(A/h+Bh/2)=b+\sqrt{2AB}
\le b+2\sqrt{EL\Omega/(mE_*)}\,\eta^{1/4}.
$$
$B$ has inverse time units. Zero fields give no declaration. A discontinuous pulse edge needs a variation charge at the edge. Incorrect marks require a separate audit and regularity for the corrected densities.

### Sharpness of the exponent

Set $m=2$, $L=E_*=1$, $0<q<1$, $k=-\log(1-q)$, $u=2\pi$, $\ell=k(1-\cos 2ut)$. For even $n\ge4$ and $0<a\le1/4$ choose
$$
v_\pm=\sqrt{2k}\sin(ut)\sqrt{1\pm a\cos(nut)} .
$$
Both have zero area by half-period antisymmetry and energy $k$ by orthogonality. With $F=\int_0^t\ell$, $H=\int_0^t\ell(x)\cos(nux)\,dx$, survivors are $s_\pm=\exp(-F\mp aH)$. $H(1)=0$, so $b=0$ for aligned amplitudes. Projection onto the opposite wave gives
$$
e_U=(\sqrt{s_+}-\sqrt{s_-})^2/4=e^{-F}\sinh^2(aH/2),\qquad
V=\tfrac12\int_0^1 \ell e^{-F}|a\cos(nut)\cosh(aH)-\sinh(aH)|\,dt .
$$
Two integrations by parts give $H=\ell(t)\sin(nut)/(nu)+O(n^{-2})$ uniformly. Expanding the hyperbolic functions and averaging $\sin^2$ and $|\cos|$ against smooth weights gives
$$
\frac{n^2\eta}{a^2}\to\frac{\int_0^1 e^{-F}\ell^2\,dt}{8u^2}>0,\qquad
V/a\to q/\pi .
$$
Here $\int\ell e^{-F}=q$. For $a=1/n$ both terms in $v_\pm'$ are uniformly bounded, so the fourth root is necessary. At fixed $a=0.2$ the differentiated ripple has norm proportional to $n$ while the envelope derivative stays bounded. The discrepancy then survives. No claim of a best prefactor or a strict band limit.
