# A point constraint on a unit path column with a quadratic speed budget

[Reader](cheaploop.md) · [Checks](cheaploop-check.md) · [Literature and protocol](cheaploop-protocol.md)

### Variables and result

Use normalized angular measure $dm=d\theta/(2\pi)$, $\theta=2\pi t/\tau$ for period $\tau$. Let $x$ be an $H^1$ periodic unit vector in $\mathbb C^m$, $m\ge2$, with $x(0)=e_1$. Put
$$E(x)=\sum_{n\ne0}|n|\|x_n\|^2,\quad
D(x)=\int\|x'\|^2dm,\qquad P(x)=\int(1-|x_1(\theta)|^2)dm,$$
where $x_n$ in the sum denotes a Fourier coefficient, and $x_1(\theta)$ the first path amplitude. This $E$ is the Dirichlet integral of the harmonic filling divided by $2\pi$. It is dimensionless. It drops the mean of the column. It does **not** drop the mean by any claim about the absolute action of a physical optical field. The [53K flat-pulse model](closedmixer-proof.md) gives the observable $P$.

Write $M(p,B)$ for the infimum of $E$ with $D\le B^2$ and $P\ge p$, for fixed $0<p<1$. Set $a=\arcsin\sqrt p$. With natural logarithms and Euler's constant $\gamma_{\rm E}$,
$$\boxed{\quad
\frac{a^2}{M(p,B)}=4\log B+4\log\log B+
2\left[\log(8/a^2)+\gamma_{\rm E}+1\right]+o(1),\quad B\to\infty .
\quad}$$
In particular with no speed ceiling the infimum is zero and is not attained. A cost-zero continuous column is constant. The endpoints $p=0,1$ are excluded from the expansion. At zero the constant is feasible, and at one continuity at the pinned point rules out exact full transfer.

### 1. Two real paths suffice

Use the identity
$$E(x)=\iint\frac{\|x(t)-x(s)\|^2}{4\sin^2((t-s)/2)}\,dm(t)\,dm(s).$$
It follows from Parseval and the norm of the length-$|n|$ geometric sum. Replacing $x$ by $(|x_1|,\|x_\perp\|)$ contracts all chords and the derivative norm while keeping $P$. Write the resulting unit pair as $(\cos f,\sin f)$, $0\le f\le\pi/2$, $f(0)=0$. The arc coordinate is Lipschitz on this quadrant and $D(f)\le D(x)$. Each such pair is realized by a real rotation starting and ending at identity. Consequently the result is independent of the number of paths. For angle increments $u$ the exact squared chord is $W(u)=2(1-\cos u)$.

### 2. A usable finite lower bound

Define for $\lambda>0$
$$K(\theta)=\sum_{n\ne0}\frac{e^{in\theta}}{|n|+\lambda n^2},\quad
S=K(0),\quad R=-S'=2\sum_{j\ge1}(1+\lambda j)^{-2},$$
where the prime on $S$ means differentiation in $\lambda$. If $E=E(x)<1$, set $v=E/(1-E)$. For every $\lambda>0$,
$$p\le v+\sin^2\left(\min\left\{\frac\pi2,\sqrt{S(v+\lambda B^2)}\right\}\right). \tag{1}$$
To prove this, fill the contracted real pair harmonically by $Y$. At any interior point $z$, precompose with a disk automorphism taking zero to $z$. Conformal invariance in two dimensions preserves the energy. The boundary mean becomes $Y(z)$, so $1-\|Y(z)\|^2$ is the boundary variance and is at most $E$ by Parseval. The image lies in the nonnegative quadrant by harmonic averaging. Normalizing $Y$ back to the unit arc costs at most the factor $1/(1-E)$ in squared slope. Its angle extends $f$, hence the scalar harmonic minimum satisfies $E(f)\le v$. Also $\mathrm{Var}(f)\le E(f)$. If $A=\int f\,dm$, the point constraint and weighted Cauchy–Schwarz give $A^2\le S(E(f)+\lambda D(f))$. Taylor's theorem with $|(\sin^2)''|\le2$ gives $P\le\sin^2 A+\mathrm{Var}(f)$, proving (1). Each choice of $\lambda$ gives a valid bound, even if not optimized.

### 3. Preserve the angular coefficient through the constant term

Here the usual comparison by a fixed chord-to-arc factor loses information. We show why the nonlinear correction is small enough. Write $\mu=\log(1/\lambda)$ and take $\lambda\downarrow0$. For a competitor with mean angle $A$, set
$$g=A(1-K/S),\quad r=f-g,\qquad Q(h)=E(h)+\lambda D(h).$$
Then $r$ has mean zero and $r(0)=0$. The quadratic cross term with $g$ vanishes since $K$ represents evaluation minus the mean in this norm. Thus $Q(g)=A^2/S$ and $D(g)=A^2R/S^2$.

For $|u|\le\pi/2$ and any real $b$,
$$W(u)\ge 2bu-b^2+\tfrac12(u-b)^2-7b^4.$$
Indeed $W(u)\ge u^2-u^4/12$. If $|u|\le3|b|$ use $u^4/12\le7b^4$. Otherwise $|u-b|>2|u|/3$ gives $u^4/12\le (u-b)^2/2$. Use $b=g(t)-g(s)$ in the double integral. The integrated fourth-power term is $O(S^{-3})$, uniformly for $A\in[0,\pi/2]$, as follows.

For $0<h\le\pi$, Hausdorff–Young bounds the fourth power of the $L^4$ norm of $K(\cdot+h)-K$ by a constant times
$$\left[\sum_{n\ge1}\left(\frac{\min(nh,2)}{n(1+\lambda n)}\right)^{4/3}\right]^3.$$
For $h\ge\lambda$ split at $1/h$ to obtain $O(h)$ (also valid for $h\ge1$). For $h<\lambda$ use the numerator $nh$ to get $O(h^4/\lambda^3)$. Integration against $dh/[4\sin^2(h/2)]$ gives $O(1+\mu)$. Since $S=2(\mu+\gamma_{\rm E})+O(\lambda)$, multiplying by $(A/S)^4$ gives the assertion. Combining with the derivative square and the vanishing quadratic cross term gives
$$E(x)+\lambda B^2\ge A^2/S+\tfrac12 Q(r)-O(S^{-3}).$$

The sum of squares of the coefficients of $K$ is uniformly bounded by $2\sum_{j\ge1}j^{-2}$. Hence $\mathrm{Var}(f)\le O(S^{-2})+2Q(r)$. For fixed $p$, $A^2\ge a^2-C_p\,\mathrm{Var}(f)$ by Taylor's bound above and bounded derivative of $(\arcsin\sqrt t)^2$ on $[0,p]$. The resulting multiple of $Q(r)/S$ is absorbed by the positive term for large $S$. This proves
$$M(p,B)\ge a^2/S-\lambda B^2-O_p(S^{-3}). \tag{2}$$

### 4. Attainment to the stated accuracy

Use the trial angle $g$ itself with $A=a+c/S^2$ for a sufficiently large fixed $c=c(p)$. It has $\mathrm{Var}(g)=O(S^{-2})$. The reverse Taylor estimate gives $\int\sin^2g\,dm\ge p$ since $\sin(2a)>0$. A real rotation is legal even if an angle leaves the quadrant. Choose $\lambda$ so $B^2=A^2 R/S^2$. Such a small solution exists for every sufficiently large $B$ by continuity and divergence at zero. The chord is at most its arc so the trial gives
$$M(p,B)\le A^2/S-\lambda B^2=a^2/S-\lambda B^2+O_p(S^{-3}).$$
This is the same $\lambda$ as may be used in (2). The argument uses $H^1$ controls. With strict slack in the target and speed the same limiting assertion follows by smooth trigonometric approximation of the angle, restoring its zero value by subtracting its value there. One can take a relative speed slack tending to zero before approximation.

Finally $S=2[\psi(1+1/\lambda)+\gamma_{\rm E}]$ by partial fractions, with $\psi$ the digamma function. Integral comparison gives $R=2/\lambda+O(1)$. Thus
$$\mu=2\log B+2\log\log B+\log(8/a^2)+o(1)$$
by taking logs of the speed equation, first using $\mu\sim 2\log B$. The two bounds give $M=a^2/S-2a^2/S^2+O_p(S^{-3})$, or $a^2/M=S+2+O_p(1/S)$. Substitution proves the expansion. No finite-$B$ optimality of the trial is claimed.
