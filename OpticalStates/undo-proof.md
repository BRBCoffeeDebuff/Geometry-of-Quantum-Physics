# 39X · Sharp cost of conditional vacuum for one measured plane

[Reader](undo.md) · [Reversal and asymptotics screen](undo-protocol.md) · [Commuting control screen](undo-commuting.md) · [Tests](undo-check.md)

## 1. One overlap fixes the partner distribution

Take [39W](twoaxis-proof.md) with unit labels $e,h$, real overlap $r\in(0,1)$, and normalized quadratures $X=X_e,Y=Y_h$. Thus $[X,Y]=2irI$, vacuum variances are one and symmetric covariance zero. The blank is the entire free vacuum $\Omega$, the photon is $\Psi=X\Omega$. Forget free propagation in comparing input and output. Allow arbitrary instruments with Kraus operators in the von Neumann algebra of these **two** quadratures, with a private independent apparatus. The larger algebra of the interval is outside this rate theorem.

$Q=X/\sqrt r$, $P=Y/\sqrt r$ are canonical with $[Q,P]=2iI$. To see the accessible factor explicitly, write $h=re+\sqrt{1-r^2}\,s$ in two physical modes. In coordinates $x=X_e,y=X_s$ change to $x,z=y-\sqrt{1-r^2}\,x/r$. Then $Y=-2ir\partial_x$ at fixed $z$. Rescaling $x$ gives ordinary position and momentum on one factor, which generate all bounded operators there. The vacuum restriction has characteristic function $\exp[-(a^2+b^2)/(2r)]$ for $\exp[i(aQ+bP)]$. Thus its density is
$$
\rho=\sum_{j\ge0}\lambda_j|j\rangle\langle j|,\qquad
\lambda_j=(1-q)q^j,\qquad q=\frac{1-r}{1+r}.
$$
Indeed summing oscillator diagonal displacement matrix elements $e^{-u/2}L_j(u)$ at $u=a^2+b^2$ with those weights gives the characteristic function by the Laguerre generating series. Equivalently use the [Gaussian mode decomposition](undo-protocol.md). Here $X=\sqrt r(a+a^\dagger)$ on this factor. The vacuum is pure on the full field and has expansion $\sum_j\sqrt{\lambda_j}|j\rangle|j'\rangle$ for orthonormal partner states. This entails no spatial factorization of the continuum. These are levels of a canonical **mode**, not physical input photon counts. All probabilities and $r$ are dimensionless.

Write $p$ for the probability of a yes flag on $\Psi$, $F$ for the conditional probability of global vacuum, $d$ for the yes probability on $\Omega$. Define $P_r(\epsilon)=\sup p$ over $p>0$ with $1-F\le\epsilon$, taking zero for an empty set. There is initially no restriction on $d$. Then
$$
\boxed{\displaystyle
\lim_{\epsilon\downarrow0} P_r(\epsilon)\log(1/\epsilon)
=C_r=\frac{\pi^2r}{4}\log\frac{1+r}{1-r}.}
$$
Logs are natural. The cubic gives $C_r=5.9604828603\ldots$. This asymptotic expression can exceed one if misused at moderate error. Use the finite witnesses below instead.

## 2. The least response to multiplication by position

Let $\Pi_n$ project onto levels $0,\ldots,n-1$. Put $\sigma_n=\min_{\xi\in\Pi_n,\|\xi\|=1}\|X\xi\|$ with the range of the projection understood. The positive minimum squares to the bottom eigenvalue of $\Pi_n X^2\Pi_n$ on its range. The **rectangular** map $X\Pi_n$ reaches level $n$.

Under the vacuum Gaussian measure for $Q$ in the accessible oscillator's own ground state, the allowed functions are polynomials in its coordinate $x$ of degree below $n$. Split into even and odd. For $t=x^2/2$ the respective polynomial weights are proportional to $t^{-1/2}e^{-t}$ and $t^{1/2}e^{-t}$. The even block has dimension $m=\lceil n/2\rceil$, the odd one $\lfloor n/2\rfloor$. For each odd trial the same polynomial in $t$ in the even block has no larger Rayleigh quotient by $\mathbb E[t^2]\ge\mathbb E[t]^2$ under its squared weight. The minimum is even. The compression of multiplication by $t$ has eigenvalues at the zeros of $L_m^{(-1/2)}$ by the three-term recurrence. Hence
$$
\sigma_n^2=2r\,z_{m,1}^{(-1/2)},\qquad
n\sigma_n^2\longrightarrow r\pi^2/4.
$$
Here $z_{m,1}$ is the first positive zero. The [Mehler–Heine formula](https://dlmf.nist.gov/18.11.E6), locally uniform with the limiting value at zero, gives $m z_{m,1}\to\pi^2/16$ since $J_{-1/2}$ has first zero $\pi/2$. Uniformity excludes earlier zeros and the limiting zero is simple. Squaring an already truncated position instead would falsely give zero for odd $n$.

## 3. An upper bound valid for every readout on the pair

Keep a purification of all the yes records. The component along $\Omega$ is an apparatus vector of norm $\sqrt{pF}$. Taking the apparatus matrix element in its unit direction gives a contraction $K$ with
$$
\|(K X-\sqrt{pF}I)\sqrt\rho\|_{\rm HS}^2
=\sum_j\lambda_j\|(KX-\sqrt{pF}I)|j\rangle\|^2
\le p(1-F).
$$
This only discards orthogonal errors. The formula is well-defined because $\mathrm{tr}(\rho X^2)=1$. On the first $n$ levels the operator norm of the discrepancy is at most $\sqrt{p\epsilon/\lambda_{n-1}}$. Apply it to the minimizing vector of §2. Since $K$ cannot increase norm,
$$
\sqrt p\left(\sqrt{1-\epsilon}-\sqrt{\epsilon/\lambda_{n-1}}\right)\le\sigma_n .
$$
Every positive parenthesis gives a finite upper bound. Put $L=\log(1/\epsilon)$, $b=\log(1/q)$ and $n=\lfloor(1-\delta)L/b\rfloor$ for fixed $0<\delta<1$. The parenthesis tends to one and the limiting upper estimate for $pL$ is $C_r/(1-\delta)$. Send $\delta$ to zero. At exact zero error one can directly take $n\to\infty$.

## 4. A matching filter with a computable error

Invert $X\Pi_n$ on its finite-dimensional image with values in $\Pi_n$ and extend by zero on the orthogonal complement. Call this inverse $L_n$. Its norm is $1/\sigma_n$, so $K_n=\sigma_n L_n$ is a contraction. The complement $\sqrt{I-K_n^\dagger K_n}$ completes an abstract instrument. This construction assumes arbitrary control of the measured pair. Synthesis by the two Gaussian probes of 39W has not been shown.

For $j<n$, $L_n X|j\rangle=|j\rangle$. For $j\ge n$ the image is orthogonal to $|j\rangle$ and for $j>n+1$ it vanishes. Write $b_j=\|L_n|j\rangle\|^2$, $w=1-q^n$ and $T=(1-q)q^n r[n b_{n-1}+q(n+1)b_n]$. Orthogonality of partner labels gives the full infinite-dimensional result
$$
p_n=\sigma_n^2(w+T),\quad F_n=\frac{w^2}{w+T},\quad
1-F_n=\frac{w q^n+T}{w+T},\qquad
d_n=\sigma_n^2\sum_{j=0}^n\lambda_j b_j .
$$
The overlap amplitude is $\sigma_n w$, since the unresolved columns have zero diagonal. The tail $T=O_r(n^2q^n)$ follows from the norm bound. Take $n=\lceil(1+\delta)L/b\rceil$. Eventually $1-F_n\le\epsilon$ and $p_n L\to C_r/(1+\delta)$. Sending $\delta$ to zero proves the matching lower bound. No optimization of finite-error prefactors or of false alarms has been used.

## 5. Both endpoints change the law

For $r=1$ the mode is complete. The contraction $|0\rangle\langle1|$ succeeds with certainty and is silent on vacuum. This endpoint violates the compact conjugate-weight condition for 39W. For $r=0$ the algebra is abelian, with the incoming wave function $x$ relative to the vacuum measure, a standard Gaussian in $x$. A yes vector in the apparatus has length $g\le |x|$ pointwise. The vacuum amplitude norm is at most $\int g$ with equality at common direction and phase. At fixed $\int g^2=p$ the maximum is $g=\min(|x|,t)$, because it pointwise maximizes $g-g^2/(2t)$ and the norm fixes $t$. The multiplier $g/x$ realizes this choice outside the null set $x=0$. Extra commuting coordinates cannot improve it. This uses the [known clipped amplitude construction](undo-commuting.md).

Writing $a=\sqrt{2/\pi}$, the integrals near zero give $\int g=t-a t^2/2+O(t^4)$ and $\int g^2=t^2-2a t^3/3+O(t^5)$. Thus $1-F=a t/3+O(t^2)$ and
$$
P_0(\epsilon)\sim(9\pi/2)\epsilon^2 .
$$
Indeed $F$ decreases with $t$, since differentiating the two moments gives $\Pr(|x|>t)$ and $2t\Pr(|x|>t)$ and $g^2\le t g$. The three regimes use the same photon and global vacuum readout. The available field observables change. None of these limits is uniform in the angle.
