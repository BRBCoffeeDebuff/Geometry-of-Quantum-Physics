# 38G · A sharp binary approximation from the largest missing angle

[Reader](binary.md) · [Prior work](binary-protocol.md) · [Checks](binary-check.md)

## 1. What is optimized

Use the [38F field model](memory-proof.md). Write $P=\Pi_L$ for the real orthogonal projection describing the raw field available in the recording. Denote by $U$ the span of an orthonormal finite list of real action templates supported on $[0,1]$, and by $P_U$ its projection. The ideal history law on coherent labels is
$$
p(q)=\alpha\exp[-\lambda\|P_Uq\|^2],\qquad \|q\|^2\le M .
$$
Here $M>0$ is an upper bound on mean occupation, $0<\lambda\le1$ and $0<\alpha\le\alpha_{\max}(U,\lambda)$ as in [38D, Eq. 2](filters-proof.md). The label and action normalization, Gaussian vacuum, binary response and existence of a record are assumed. No independent frequency cap is imposed. This proof concerns the complete real action ball. Restricting to selected sources can reduce the error.

Compare the best uniform absolute probability errors
$$
D_C=\inf_f\sup_q |p(q)-f(Pq)|,\qquad
D_Q=\inf_B\sup_q |p(q)-\langle q|B|q\rangle|.
$$
The first competitor may use any rule in $[0,1]$ on noiseless mean data. The second uses one fixed effect $0\le B\le I$ in the algebra of the recorded raw field. Calibration can depend on the target, window and budget, never on hidden parts of the trial. Equal $Pq$ implies identical local coherent states by [38F, §2](memory-proof.md), so $D_C\le D_Q$. This loss is the total variation distance of two Bernoulli laws. The outcome bit itself is not an estimator with this absolute loss.

Put
$$
e=\|(I-P)P_U\|^2,\quad b=\sqrt e,\quad a=\sqrt{1-e}.
$$
Here $b$ is the sine of the largest principal angle between $U$ and its accessible image. For full loss of a direction set the angle to $\pi/2$. The Gram eigenvalue in 38F gives $e$.

**Result.** If $e=0$ both errors vanish. If $e\ge1/2$ both equal $\alpha(1-e^{-\lambda M})/2$. For $0<e<1/2$, put
$$
c=1-2e,\qquad w(x)=2ab\sqrt{x(M-x)},\qquad
w'(x_*)=c\tanh(\lambda w(x_*)),\quad eM<x_*<M/2 .
$$
Then
$$
\boxed{D_C=\alpha e^{-\lambda(eM+cx_*)}\sinh(\lambda w(x_*)).} \tag{1}
$$
One template gives $D_Q=D_C$ exactly. A sufficient condition for equality for multiple templates follows in §4. Every fixed finite list in the history problem has the same leading classical and quantum error as $L\to\infty$.

## 2. Lower bound by a pair of indistinguishable histories

Let $u$ be a unit eigenvector of the residual Gram operator $P_U(I-P)P_U$ on $U$ at $e$. When $0<e<1$, put $v=Pu/a$ and $n=(I-P)u/b$. These are orthogonal unit vectors, with $P_Uv=au$ and $P_Un=bu$. For every $x\in[0,M]$ the pair
$$
q_\pm=\sqrt x\,v\pm\sqrt{M-x}\,n
$$
has the same observed field. Their matches are $a\sqrt x\pm b\sqrt{M-x}$ in the one direction $u$. If $e\ge1/2$, choose $x=a^2 M$. The plus sign attains squared match $M$, while a smaller negative hidden coefficient $-a\sqrt x/b$ cancels the match completely. The extreme probabilities of the entire ball therefore occur at identical data. A constant effect at their midpoint is optimal. For $e=1$ use $0$ and $\sqrt M\,u$.

For $0<e<1/2$, in $eM\le x\le a^2M$ the half-difference is
$$
D(x)=\alpha e^{-\lambda(eM+cx)}\sinh(\lambda w(x)).
$$
Its derivative has the sign of $w'-c\tanh(\lambda w)$. At $eM$ we have $w'=c$, while at $M/2$ the derivative is negative. The left side decreases strictly up to $M/2$ while the right side increases. Beyond $M/2$ the left side is nonpositive. Thus the unique interior maximizer is $x_*$. The [classical midpoint principle](binary-protocol.md) or just the triangle inequality on this pair gives $D_Q\ge D_C\ge D(x_*)=:D$.

## 3. One Gaussian curve meets the bound for every visible field

Let $W=PU$ denote the image subspace and $x=\|P_W q\|^2$, known from $Pq$. The actual squared match always lies between
$$
h(x)=(a\sqrt x-b\sqrt{M-x})_+^2,\qquad
j(x)=
\begin{cases}
(a\sqrt x+b\sqrt{M-x})^2,&x\le a^2M,\\
M,&x\ge a^2M .
\end{cases}
$$
For the lower bound, the singular values of $P_U$ on $W$ are at least $a$ and $\|P_U(I-P_W)\|=b$. Apply the reverse triangle inequality. For the upper bound take the supremum of $(q,u')$ over unit $u'\in U$. Its visible length $s=\|P_Wu'\|$ lies in $[a,1]$. Maximize $s\sqrt x+\sqrt{1-s^2}\sqrt{M-x}$ there. The flat upper cap is essential for several shapes. These envelopes can be loose away from the worst pair.

The function $h$ is convex and $j$ is concave. On the middle interval they are $eM+cx\mp w(x)$, with zero derivative at the respective joins to their constant pieces. Write $F=\alpha e^{-\lambda h}$, $G=\alpha e^{-\lambda j}$. We seek a prediction $f$ with
$$
F-D\le f\le G+D .
$$
The function $\log(G+D)$ is convex by log-sum-exp. Where $F>D$, $\log(F-D)$ is concave since $z\mapsto\log(e^z-D)$ is increasing and concave. Its domain here is an interval. At $x_*$ the two log curves have equal values and derivatives because $F-G=2D$ and $F'=G'$. Their common tangent separates them everywhere. Exponentiating it yields the prediction
$$
f(x)=\beta e^{-\tau x},\qquad
z=\lambda w(x_*),\quad
\tau=\lambda c\,\mathrm{sech}^2 z,\quad
\beta=\alpha e^{-\lambda(eM+cx_*)+\tau x_*}\cosh z . \tag{2}
$$
Indeed the tangent slope is $-\lambda(h'F+j'G)/(F+G)=-\tau$. Where $F\le D$ the lower requirement holds automatically. Together with the pair in §2 this proves (1), once $f$ is bounded by one.

In fact $\beta\le\alpha$. Put $t=\tanh z=w'(x_*)/c$. Using $\log\cosh z\le z\tanh z$ gives
$$
\frac1\lambda\log(\beta/\alpha)
\le -eM + t(w-x_*w')
= -eM + \frac{a^2b^2 M(M-2x_*)}{c(M-x_*)}\le0 .
$$
The last step is precisely $x_*\ge eM$. Also $0\le\tau\le\lambda$. This estimate matters for the physical realization.

## 4. Achieving the curve in the interval algebra

For one template $W$ is spanned by the normalized visible direction $v$. Measure the field quadrature $X_v$ with coherent mean $2(v,q)$ and variance one. Given value $z'$ assign a blank with probability
$$
\frac{\beta}{\sqrt{1-\tau/2}}
\exp\left[-\frac{\tau(z')^2}{2(2-\tau)}\right].
$$
The maximum is at most one since $\beta\le\alpha\le\sqrt{1-\lambda/2}\le\sqrt{1-\tau/2}$. Gaussian averaging gives (2), by [38D](filters-proof.md). The quadrature is affiliated to the observed field algebra by closure of the accessible real subspace. A bounded acceptance function gives one fixed effect. Thus the usual quantum noise costs no further **uniform probability error** here. Individual records are still random. A finite bandwidth or a constraint on the new vacuum response would be a different problem.

For any finite list the same curve is implementable if
$$
\beta\le\alpha_{\max}(W,\tau). \tag{3}
$$
Use the block construction of 38D on an orthonormal basis of $W$, including canonical oscillator effects for noncommuting pairs. Those modes belong to the accessible algebra because they are generated by its quadratures. The criterion is necessary for this curve on all labels by 38D. Failure of (3) alone does not rule out other minimax effects. Replacing $\beta$ by the smaller of it and the ceiling always gives
$$
0\le D_Q-D_C\le(\beta-\alpha_{\max}(W,\tau))_+ . \tag{4}
$$

## 5. Universal leading behavior for a fixed finite list

As $L\to\infty$, $P$ increases strongly to the full real past projection by [33K](../ActionScale/overlap-proof.md). Write $V$ for the frame of the original list, $R=(I-P)V$ and $V_L=PV(I-R^*R)^{-1/2}$ for the projected orthonormal frame. Then $\|R\|=\sqrt e\to0$, and $V_L=V-R+O(e)$. Each column of $R/\sqrt e$ tends weakly to zero whenever $e>0$. It lies in the past and is orthogonal to every fixed shorter interval subspace once the interval is long enough. Their union is dense in the past. Therefore, for fixed bounded $J$ and a finite list,
$$
V_L^*JV_L-V^*JV=o(\sqrt e).
$$
Singular values of finite matrices are Lipschitz in operator norm. The ceiling in [38D, Eq. 2](filters-proof.md) is the product over **all** singular values $s_i$ of $\sqrt{1-\lambda(1-s_i)/2}$, including zeros. It is Lipschitz here, and decreasing in sensitivity. Since $\tau\le\lambda$ and $\beta\le\alpha$, the right side of (4) is $o(\sqrt e)$ even at saturated calibration. With strict vacuum slack, (3) holds eventually.

Divide (1) by $\sqrt e$ and maximize the limiting function. Equivalently, the pair contrast divided by $\sqrt e$ converges uniformly for $x\in[0,M]$ to $2\alpha\lambda e^{-\lambda x}\sqrt{x(M-x)}$, whose maximum is interior. Hence for $e\downarrow0$ along these recording lengths,
$$
D_Q\sim D_C\sim 2\alpha\lambda e^{-\lambda x_0}\sqrt{x_0(M-x_0)}\,\sqrt e,\qquad
x_0=\frac{M}{1+\lambda M+\sqrt{1+(\lambda M)^2}} . \tag{5}
$$
The zero-visible comparison is only of order $e$. Opposite hidden corrections to a **nonzero** visible wave give the leading obstruction. The [38F squared error](memory-proof.md) thus gives a probability error decaying as $L^{-1/2}$ for a nonzero template integral and $L^{-3/2}$ for a balanced single template with nonzero first moment. This argument need not be uniform over growing lists. No detector dynamics or irreversible record has been inferred.
