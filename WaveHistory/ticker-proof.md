# 27Y · A sharp clock and erasure tradeoff on the four-level array

[Physical picture](ticker.md) · [Precedents](ticker-protocol.md) · [Numerical checks](ticker-test.md)

## Model, clock and two distinct tests

Use the [27X array](edges-proof.md). Arithmetic on two-bit labels is XOR. The map $M$ cycles $1,2,3$ and fixes 0. It satisfies $I+M+M^2=0$. In the following convenient order the encoder is
$$
 V|s\rangle=\sum_{f=0}^3\sqrt{r_f}\,e^{i\phi_{sf}}
 |f\oplus M^2s,\ f\oplus Ms,\ f\oplus s\rangle,\qquad
 r_f\ge0,\quad\sum_f r_f=1.
$$
Thus the three registers have coordinates $z_i=f\oplus U_i s$, where $(U_A,U_B,U_C)=(M^2,M,I)$. Any two identify both $s$ and $f$. The weighted sum uses coherent amplitudes. No measurement of $f$ is made. The phases may be arbitrary and known.

1. Erase any one register in an otherwise stationary device. The optimum entanglement fidelity for recovery of the logical system entangled with a four-dimensional reference is $F=(\sum_f\sqrt{r_f})^2/4$ by [the flagged-channel calculation](edges-proof.md#exact-reduced-channel). We use squared overlap. This score is the same for every choice of missing register.
2. With **all** registers present, ask for a continuous logical generator $G=G^\dagger$ with trace zero. Physical generators $H=H_A+H_B+H_C$ are sums of one-register Hermitians extended by identity. No extra systems, noise, communication, feedback, postselection or intermediate recovery. Dimensionless rates multiply $\hbar\Omega$ for energies and $\theta=\Omega t$ for evolution. The ideal is $e^{-i\theta H}V=Ve^{-i\theta G}$ up to a common phase. The lab clock, angular rate and, if energies are quoted, $\hbar$ enter as inputs.

The overlap of the evolved and intended pure states with a maximally entangled reference is $b(\theta)=\operatorname{tr}(e^{i\theta G}V^\dagger e^{-i\theta H}V)/4$. Taylor expansion using Hermiticity gives
$$
 1-|b(\theta)|^2=D(H,G)\theta^2+O(\theta^4),\qquad
 D(H,G)=\min_{c\in\mathbb R}\frac14\|(H-cI)V-VG\|_F^2 .
$$
Indeed $b(-\theta)=\overline{b(\theta)}$ by cyclicity. The optimal $c$ is $\operatorname{tr}(V^\dagger HV-G)/4$. Equivalently this is the squared speed of the relative state in the ray metric. For a differentiable control it describes just the tangent, with a remainder $o(\theta^2)$. For constant generators $D=0$ implies equality to all orders by taking powers. The metric is dimensionless per squared angle.

## The minimum over all independent generators

Write $G=G_{\rm diag}+G_{\rm off}$ in the fixed logical label basis. Define
$$
 \lambda(r)=\begin{cases}
 16/\sum_f(1/r_f)&\text{all }r_f>0,\\
 0&\text{at least one }r_f=0.
 \end{cases}
$$
Then
$$
 \boxed{\displaystyle
 \min_H D(H,G)=\frac{\|G_{\rm off}\|_F^2+\lambda(r)\|G_{\rm diag}\|_F^2}{4}.}
$$

**Reduction.** An off-diagonal one-register operator changes a row in only one coordinate. The other two still identify the original row. The changed row is outside the full array, orthogonal to all possible targets. Such terms cannot improve the optimum. A diagonal operator maps each input column to the same rows. It never contributes in the disjoint rows needed for $VG_{\rm off}$. This proves the first term and removes all phases from the remaining squared residual. The offset can be included in the constant physical field.

**Projection.** For a traceless diagonal target put $G(s)=\sum_{\chi\ne1}g_\chi\chi(s)$. Here the three nonconstant characters are signs $(-1)^{u\cdot s}$ with $u$ a nonzero binary pair and the dot taken modulo 2. They are orthonormal under uniform $s$. The local sign $\chi(U_i^{-1}z_i)$ equals $\chi(s)\chi(U_i^{-1}f)$. For fixed $\chi$, as $i$ varies these last three signs give all nonconstant characters of $f$. Thus each target coefficient can be optimized independently. A normalized target coefficient 1 must be approximated by a real function $k(f)$ with **unweighted** sum zero. That is exactly the whole span available. Its squared error is $\sum_f r_f(1-k(f))^2$.

For positive weights the unweighted sum of the residuals is 4. Cauchy–Schwarz gives the lower bound $16/\sum 1/r_f$, attained by
$$
 1-k(f)=\frac{4}{r_f\sum_j(1/r_j)} .
$$
With a missing component choose $k=1$ on the support and adjust a missing value to give zero sum. The field coefficients are just the three sign projections of $k$. Multiplying by each $g_\chi$ realizes all required terms simultaneously. Parseval in $s$ proves the claim.

In particular, any nonzero diagonal clock is exact **if and only if** at least one component is missing. Such a code has $F\le3/4$ by Cauchy–Schwarz, and three equal surviving weights saturate this. At uniform weights $\lambda=1$ and doing nothing is initially optimal. This is consistent with the [Eastin–Knill proof](https://arxiv.org/pdf/0811.4262#page=3). The 75% cutoff is specific to this array, the stated fidelity and the independent Hamiltonians, with zeros allowed.

**Worst input check.** For one balanced sign $G(s)=\chi(s)$ the optimal residual $A=HV-VG$ has orthogonal columns of squared norm $\lambda$, so $A^\dagger A=\lambda I$. For any pure input with any reference the first nonzero coefficient of the squared purified distance is $\langle A^\dagger A\rangle-|\langle V^\dagger A\rangle|^2\le\lambda$. The maximally entangled input attains it and already bounds any proposed generator below. Thus the optimum worst-input squared speed is also $\lambda$. In the [Liu–Zhou normalization, Eqs. (11)–(12)](https://arxiv.org/pdf/2111.06355#page=5), the minimized local violation is $2\sqrt{\lambda}$. This compares derivatives at zero. There is no claim that this optimizer minimizes a finite-time maximum.

## Correct mean charge can conceal leakage

For a diagonal target normalized by $\operatorname{tr}G^2/4=1$, the optimum above has $\mathbb E_r k=1-\lambda$ and $\mathbb E_r k^2=1-\lambda$. Its compression $V^\dagger HV$ is $(1-\lambda)G$ and the component leaving the code has squared reference norm $\lambda(1-\lambda)$. Together with the squared rate bias $\lambda^2$ this gives $D=\lambda$.

If exact compression $V^\dagger HV=G$ is required, divide the optimizing field by $1-\lambda$ for $\lambda<1$. The new squared leakage is $\lambda/(1-\lambda)$. It is minimal because on the zero-sum subspace the weighted inner product with the target equals that with its projection. A unit response therefore needs squared norm at least $1/(1-\lambda)$ by Cauchy–Schwarz. Apply this argument to each character. At uniform weights no exact compression is possible. Matching the mean is weaker than matching the full motion. Near uniformity large rates may be needed, and the optimization imposes no fixed power budget.

## Sharp lower envelope at fixed recovery

For the balanced sign clock, set $a=\frac14(\max\{0,\sqrt F-\sqrt{3(1-F)}\})^2$. Then
$$
 \boxed{\lambda\ \ge\ \frac{16a(1-a)}{1+8a}.}
$$
For $F\in[1/4,3/4]$ the bound is zero. It is attained with a missing component by continuously varying the other three from a point mass to equal weights. For $F>3/4$ it is attained with $(a,(1-a)/3,(1-a)/3,(1-a)/3)$ in any order.

To prove sharpness, let $x_f=\sqrt{r_f}$, with $\sum x_f=2\sqrt F$ and $\sum x_f^2=1$. For fixed $x_i$ the three others sum to at most $\sqrt{3(1-x_i^2)}$. Thus $x_i\ge u=\sqrt a>0$. Let $v=\sqrt{(1-a)/3}$. The vector $(u,v,v,v)$ has exactly these two moments. For $3/4<F<1$, take the quadratic $Q$ interpolating $h(x)=1/x^2$ at $u$ and matching both value and derivative at $v$. The Hermite remainder has sign of $h'''(\xi)(x-u)(x-v)^2$, nonpositive for $x\ge u$. Consequently
$$
 \sum_f 1/r_f\le\sum_f Q(x_f)=Q(u)+3Q(v)=1/a+9/(1-a).
$$
Take reciprocals. The endpoints follow directly. This is an elementary moment bound applied to a specific optimization. The search does not establish mathematical priority.

## Controls and a tick that hides the motion

For $r=(a,(1-a)/3,(1-a)/3,(1-a)/3)$ and the balanced sign, choose
$$
 H_0(z_A,z_B,z_C)=-\sum_{i=A,B,C}\chi(U_i^{-1}z_i).
$$
Its row values are $\chi(s)$ when $f\ne0$ and $-3\chi(s)$ when $f=0$, by the character sum. The unconstrained best initial field is $(1-4a)H_0/(1+8a)$, and exact compression uses $H_0/(1-4a)$ if $a\ne1/4$. These choices follow by minimizing $(1-a)(1-t)^2+a(1+3t)^2$ over the multiplier $t$ and checking the projection above. The unscaled field is used for the **finite tick** comparison. These are distinct controls.

For the unscaled motion the overlap in logical column $s$, measured relative to the intended phase, is $1-a+a e^{4i\theta\chi(s)}$. Thus
$$
 |b(\theta)|^2=(1-a+a\cos(4\theta))^2,\qquad
 \Pr(\text{in code})=1-4a(1-a)\sin^2(2\theta).
$$
The second probability sums all encoded outputs. At $\theta=\pi/2$ the rotation is exact for all inputs, and at $\theta=\pi/4$ the two expressions coincide at $(1-2a)^2$. At intermediate angles there may be an additional error within the encoded subspace. For $a=1/4$ the best *initial* local choice is constant and gives no clock at all, even though $H_0$ gives the exact tick.

For the equal-weight overlap, compare [Khoury et al., PRA (2018), Eq. (11)](https://arxiv.org/pdf/1711.01890#page=2). Their extremal phase pattern already has three components advancing and one turning backwards at triple speed. [27Z](winding.md) separates this known geometry from the control constraints across inputs.

Any pair can jointly implement the diagonal field $H_{AB}=\chi(a_{\rm out}\oplus b_{\rm out})$, where $a_{\rm out},b_{\rm out}$ are the first two output symbols. It obeys $H_{AB}V=VG$ exactly at every weight. It is a product of two sign matrices as a **Hamiltonian**. Exponentiating that interaction is generally a joint gate. Each one-site term of $H_0$ has spectral width 2, their sum has width 6 and this joint field has width 2 in units of $\hbar\Omega$. Widths scale by the absolute multiplier when rates change. These are energy spans, not an estimate of dissipated work.

Finally let $S$ be the discrete Fourier matrix with negative exponential. For a literal cyclic shift of the four encoded slot labels use $G_{\rm move}=S^\dagger\operatorname{diag}(-3/2,-1/2,1/2,3/2)S$. At $\theta=\pi/2$ it advances by one slot up to global phase. Its diagonal vanishes. The best initial squared error is $5/4$ for **every** weight, the error of the zero generator. This rules out exact continuous local tracking for a moving slot in this basis. At uniform weights the pair can coherently decode into label and flag as in 27X, apply $G_{\rm move}$ on the label and re-encode. The flag is independent of the label, so this works on all superpositions. A change of logical basis must also transform the physical encoding and the proposed observable.
