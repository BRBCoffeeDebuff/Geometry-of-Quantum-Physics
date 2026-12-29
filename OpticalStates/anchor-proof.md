# 38H · A strict calibration obstruction and two levels of measurement

[Reader](anchor.md) · [Prior work](anchor-protocol.md) · [Checks](anchor-check.md)

## 1. Definitions and the noiseless optimum

Use the [one-template notation of 38G](binary-proof.md). The target is $p(q)=\alpha e^{-\lambda(u,q)^2}$ on $\|q\|^2\le M$, with $M>0$, $0<\lambda\le1$ and $0<\alpha\le\sqrt{1-\lambda/2}$. Let $e=\|(I-P)u\|^2$, $a=\sqrt{1-e}$, $b=\sqrt e$. First take $0<e<1$. Then $u=av+bn$ where $v$ and $n$ are unit visible and invisible directions. An input and its visible projection give identical probabilities for any interval effect. For any candidate rule require its vacuum blank in $[\alpha-\delta,\alpha+\delta]\cap[0,1]$ and write $\gamma=\max(0,\alpha-\delta)$.

For a noiseless rule on $Pq$, the optimum uniform error is exactly
$$
D_C^\delta=\max\{D_C,\ \alpha(1-e^{-\lambda eM})-\delta\}. \tag{1}
$$
Here $D_C$ is [38G, Eq. 1 and its endpoint cases](binary-proof.md). Only the recording $Pq=0$ is constrained by the new requirement. For it the target ranges from $\alpha e^{-\lambda eM}$ to $\alpha$. Moving the midpoint to the nearest allowed value if needed gives (1). At other recordings ordinary midpoints suffice. Even a continuous rule can achieve this bound. For visible square $x=(v,q)^2$ let
$$
G(x)=\alpha e^{-\lambda(a\sqrt x+b\sqrt{M-x})^2},\qquad
F(x)=\alpha e^{-\lambda(a\sqrt x-b\sqrt{M-x})_+^2}.
$$
These are the extremes after discarding visible directions perpendicular to $v$. They occur for observations parallel to $v$, so $F-G\le2D_C$. The continuous choice $\min(\alpha,G(x)+D_C^\delta)$ lies within $D_C^\delta$ of the entire interval and meets the vacuum constraint.

## 2. A lower bound for every interval effect

Prepare the two labels
$$
q_\pm=\pm(\sqrt x\,v+\sqrt{M-x}\,n)
$$
with equal probabilities, without a sign side channel. Both targets equal $G(x)$. On the available field the mixture is indistinguishable from the mixture of $\pm\sqrt x\,v$. Bounding the latter with unrestricted effects on its entire complex mode can only weaken a lower bound on the error. Extra modes in fixed states compress to an effect on that mode.

Split the coherent ket of the representative into unnormalized even and odd number components $u_e,u_o$. Sign averaging gives a sum of their projectors, with
$$
\|u_e\|^2=e^{-x}\cosh x,\qquad
|\langle\Omega,u_e\rangle|^2=e^{-x}
$$
for vacuum $\Omega$. Drop the nonnegative odd contribution. The [pure-state test with a fixed vacuum response](anchor-protocol.md) on the even component shows that the mixture's mean blank probability is at least
$$
A_\gamma(x)=e^{-x}\left[\sqrt\gamma-\sqrt{2(1-\gamma)}\sinh(x/2)\right]_+^2. \tag{2}
$$
To see this, let $\psi=u_e/\|u_e\|$ and $s=|\langle\Omega,\psi\rangle|=1/\sqrt{\cosh x}$. With blank probabilities $g$ on vacuum and $y$ on $\psi$, Cauchy–Schwarz on $B$ and $I-B$ gives $s\le\sqrt{gy}+\sqrt{(1-g)(1-y)}$. Thus $y\ge[s\sqrt g-\sqrt{(1-s^2)(1-g)}]_+^2$, increasing in $g\ge\gamma$. Multiply by $\|u_e\|^2$. The bound at fixed $x$ is tight with full access to the representative. In the nonzero case project onto the unit vector with vacuum coefficient $\sqrt\gamma$ and remaining component opposite to the nonvacuum part of $\psi$. When the right side is zero a suitable scaled projection orthogonal to $\psi$ suffices. Take zero acceptance on odd parity. This optimizer need not be local or work at other $x$.

It follows that
$$
\boxed{D_Q^\delta\ \ge\ \max\left(D_C^\delta,\ \sup_{0\le x\le M}[A_\gamma(x)-G(x)]\right).} \tag{3}
$$
An average excess bounds at least one error over the two signs. There is no need to assume that the receiver itself is symmetric.

**Strict separation.** If $0<e<1$ and the second term in (1) is at least the first, the quantum error is strictly larger. Indeed the second term is then positive and $\gamma=\alpha-\delta$. Near zero, $A_\gamma(x)=\gamma+O(x)$, while
$$
G(x)=G(0)-2\lambda ab\sqrt M\,G(0)\sqrt{x}+O(x).
$$
At zero (3) already reaches the noiseless optimum, and its next term is strictly positive. For $e=0$ the original effect works. At $e=1$ a direct constant rule chosen for the entire interval of target values works for both, so the strictness assumptions matter. When $\delta$ allows the free solution's vacuum factor, equality holds as in 38G. In the intervening range (3) may or may not separate the errors.

**Finite energy.** The formal labels are in the action completion. An arbitrary real action label is approximable by finite-energy labels by smooth convolution. To retain an exact invisible component, first dilate its label about the center of the raw gate by a factor slightly larger than one. The half derivative transforms by the same dilation with a scalar weight, so the drive vanishes on a slightly larger interval. Convolve with a smooth compact mollifier inside the margin. Strong continuity gives convergence in action norm, the resulting half derivative has finite energy, and the drive still vanishes on the original gate. One may approximate the visible representative independently, then rescale both components together by a factor tending to one to respect the cap. The two drives, actual and representative, agree on the gate. The distance between coherent density matrices in trace distance is at most the label distance. The target is also continuous. Strict gaps persist at sufficiently good finite approximation. No uniform energy ceiling or laboratory synthesis tolerance follows from density.

## 3. A matching lower and upper calculation for one homodyne meter

In the primary case $M=\lambda=1$, $e$ is the squared missing fraction for the [arch](memory-proof.md) at $L=1$. Restrict the measurement to arbitrary randomized postprocessing $0\le h(z)\le1$ of $X_v$. Given $x$ the readings on the two visible signs have normal laws with variance one and means $\pm2\sqrt x$. Symmetrization cannot worsen the worst-case error because the allowed labels and target are sign symmetric. Write $H(x)$ for the average blank probability. The worst error is $\max_x\max(H(x)-G(x),F(x)-H(x))$.

Try accepting for $|z|\le c$ or $|z|\ge C$. Choose $c$ from the vacuum equation $2\Phi(c)-1+2\Phi(-C)=\gamma$ with standard normal CDF $\Phi$. Then
$$
H_*(x)=\Phi(c-2\sqrt x)-\Phi(-c-2\sqrt x)+\Phi(2\sqrt x-C)+\Phi(-2\sqrt x-C).
$$
Tune $C$ to equalize a positive error at $x_1$ and a negative error at $x_2>x_1$. A numerical optimization of this family would give only an upper bound. The following dual test gives a lower bound for **every** decision function on that same meter.

Relative to the vacuum density the sign mixture has likelihood $l_x(z)=e^{-2x}\cosh(2\sqrt x\,z)$. Set
$$
k=\frac{l_{x_1}(C)-l_{x_1}(c)}{l_{x_2}(C)-l_{x_2}(c)},\qquad
\eta=l_{x_1}(c)-k l_{x_2}(c).
$$
For the reported choices $0<c<C$, $k>0$, $\eta>0$ and $1-k<\eta$. Then $l_{x_1}-k l_{x_2}-\eta$ is negative exactly on the acceptance set up to its endpoints. On $z>0$ the derivative ratio $l'_{x_1}/l'_{x_2}$ decreases strictly since $y\coth y$ increases. Thus there is at most one maximum and the two intersections give the claimed signs. Pointwise minimization against this signed density proves
$$
H(x_1)-kH(x_2)\ge H_*(x_1)-kH_*(x_2)+\eta[H(0)-\gamma].
$$
The final term is nonnegative. This is the [generalized Neyman–Pearson argument](anchor-protocol.md). Hence a lower bound on the worst error for any processing of this one quadrature is
$$
\frac{H_*(x_1)-G(x_1)+k[F(x_2)-H_*(x_2)]}{1+k}. \tag{4}
$$
No stationary-point assumption is needed for the bound. The [numerical checks](anchor-check.md) compare this to a whole-interval upper bound for $H_*$. This certifies the scope of the optimization argument. A general local effect may use other degrees of freedom and is constrained only by §2 here.

## 4. Long records

For one fixed shape and exact vacuum calibration retain $\alpha$ and use $\alpha e^{-\tau x}$ with $\tau$ from [38G, Eq. 2](binary-proof.md). Since $\tau\le\lambda$ this is physical. The cost increase is at most $\alpha-\beta=O(e)$ at fixed $M,\lambda$ by the explicit formula for $\beta$ and $w=O(\sqrt e)$. Thus the common leading order $O(\sqrt e)$ and its coefficient in 38G are unchanged even with the vacuum fixed. The finite-record counterexample concerns a real difference in uniform bias at finite duration. It is not a universal penalty for all shapes, nor a conflict with quantum mechanics.
