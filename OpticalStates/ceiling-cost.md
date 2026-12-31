# 38M · The logarithmic cost of the last decimal places

[Reader](ceiling.md) · [Rate and fidelity](ceiling-proof.md) · [Prior work](ceiling-protocol.md) · [Numerical checks](ceiling-check.md)

## Claim and units

Fix $0<p<1$ and exact unconditional vacuum histogram. Write $a$ for the first threshold of [Eq. 2](ceiling-proof.md) at $\delta=0$, $y_*(x)=\min(|x|/a,1)$, and $F_*$ for the maximum one-excitation probability on signals. Let $C_p(\epsilon)$ be the infimum of the mean **matched-mode occupation on all attempts** over any two output states at this rate with conditional probability $F\ge F_*-\epsilon$. Then
$$
\boxed{C_p(\epsilon)=\frac{\varphi(a)}{3a}\log(1/\epsilon)+O_p(1)\quad\text{as }\epsilon\downarrow0.} \tag{1}
$$
The constant in the bounded term may depend on $p$. For one oscillator this is excess energy in units $\hbar\omega$. It is not a general lower bound on energy spent by controllers or on broadband energy when other modes can be populated.

## Lower bound

For any admissible pair write $y=\sqrt r$, $z=\sqrt{1-y^2}$ with $0\le y\le1$. The two output densities are $y^2d\gamma$ and $z^2d\gamma$. Purifying each branch and taking its norm derivative as in [38L §3](payment-proof.md) gives
$$
\mathbb E N\ge\int(|y'|^2+|z'|^2)d\gamma.
$$
No multiplication rule on other inputs is needed. For finite occupation these functions have local weak derivatives. At the optimum $z_*=\sqrt{(1-x^2/a^2)_+}$, hence $|z_*'|^2$ has a nonintegrable singularity $1/(2a h)+O(1)$ at distance $h$ inside either edge. The exact optimum requires infinite mean occupation, even if only the blank branch is considered.

Let $A_*=\int |x|y_*d\gamma$. Subtract the equal squared norms of $y$ and $y_*$ to get the exact identity
$$
A_*-\int |x|y\,d\gamma
=\frac a2\int (y-y_*)^2d\gamma
+\int_{|x|>a}(|x|-a)(1-y)d\gamma .\tag{2}
$$
The left side is at most $A_*-\sqrt{p(F_*-\epsilon)}=O_p(\epsilon)$. Thus $\|y-y_*\|_{L^2(\gamma)}=O_p(\sqrt\epsilon)$.

Fix $h_0<a/3$. On each interior strip $d<h=a-|x|<h_0$, take a smooth cutoff $0\le\chi\le1$ that equals one on $2d\le h\le h_0/2$, vanishes outside the strip and obeys $|\chi'|\le C/h$. Use both strips. By completing the square against $w=\chi z_*'$ and integrating by parts,
$$
\int |z'|^2d\gamma\ \ge\
\int(2\chi-\chi^2)|z_*'|^2d\gamma
-2\left|\int (z-z_*)(w\varphi)'dx\right|.
$$
The first integral is $\varphi(a)\log(1/d)/a+O_p(1)$ counting both edges. On the strips $|z-z_*|\le2|y-y_*|/z_*=O_p(h^{-1/2})|y-y_*|$ and $|(w\varphi)'|\le C_p h^{-3/2}$. The error is at most a constant times $\sqrt{\epsilon}(\int_d^{h_0}h^{-4}dh)^{1/2}=O_p(\sqrt{\epsilon}\,d^{-3/2})$ by Cauchy–Schwarz. Taking $d=\epsilon^{1/3}$ proves the lower half of (1).

## Matching finite-cost sequence

Use a layer of width $d$ inside a slightly shifted threshold $c$. At $t=|x|$ choose a **signed** signal amplitude $\operatorname{sgn}(x)y_d(t)$ and a positive blank amplitude $\sqrt{1-y_d^2}$, with
$$
y_d(t)=
\begin{cases}
t/c & 0\le t\le c-d,\\
\cos[\alpha(c-t)/d] & c-d<t<c,\\
1 & t\ge c,
\end{cases}
\quad\alpha=\arccos(1-d/c).
$$
This interpolates along the unit circle. It is piecewise smooth and continuous with square-integrable first derivatives for any fixed $0<d<c$. The angle changes at a bounded rate for fixed $d$. The derivative need not match at the two joins. By concavity of cosine over this segment, $y_d$ sits at or above the straight ramp clipped at $c$. It differs by $O_p(d)$ only on a layer of width $d$, for $c$ near $a$. The unrounded mass $m(c)=\int\min(t^2/c^2,1)d\gamma$ has strictly negative derivative at $a$. By continuity, choosing $c\in[a,a+C_p d^2]$ for a sufficiently large constant restores the exact mass $p$ for small $d$.

Now $\int(y_d-y_*)^2d\gamma=O_p(d^3)$ by the thin layer and the $O_p(d^2)$ shift of the ramp elsewhere. The second term in (2) is supported on widths at most $c-a=O_p(d^2)$ and is $O_p(d^4)$ even using $1-y_d\le1$. The phase saturates the overlap inequality, so $F_*-F=O_p(d^3)$. The occupation equals the angle derivative integral
$$
2\int_0^{c-d}\frac{\varphi(t)}{c^2-t^2}dt+
2\frac{\alpha^2}{d^2}\int_{c-d}^c\varphi(t)dt
=\frac{\varphi(a)}a\log(1/d)+O_p(1).
$$
The layer term stays bounded since $\alpha^2=O_p(d)$. Choose $d$ a sufficiently small fixed multiple of $\epsilon^{1/3}$ to obtain the other half of (1). These amplitudes define actual Hilbert-space effects and a two-outcome update by multiplication. Whether a line device can implement them with an appropriate bandwidth and work budget is open.

The derivative singularity belongs to the **blank** constraint. Ignoring failures would hide it. The estimate is a fixed-rate asymptotic, with no uniform claim as the success probability vanishes. The numerical sequence checks the coefficient without proving the theorem by a slope fit.
