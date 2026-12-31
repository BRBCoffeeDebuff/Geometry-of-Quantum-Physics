# A sharp ceiling for a translated pointer after pure loss

[Guide](lostdial.md) · [Screen and registration](lostdial-protocol.md) · [Checks](lostdial-check.md)

## Statement

Translate the position of one oscillator by $q$, then transmit it through a beam splitter of power transmissivity $0<\eta<1$, with an independent vacuum in the other input. Only the transmitted oscillator and an arbitrary previously retained memory are readable. The seed and memory are independent of $q$. One use, no intervening recovery before loss, no extra modulation or copies, all trials scored. Use $[Q,P]=i$, so vacuum position variance is $1/2$. Permit any joint measurement and arbitrarily high preparation energy. For neighboring labels spaced by $d>0$ set

$$
D=d\sqrt{\eta/(1-\eta)},\quad
w_D(\theta)=\sum_{j\in\mathbb Z} e^{-j^2D^2/4} e^{ij\theta},\qquad
A_D=\int_{-\pi}^{\pi}\sqrt{w_D(\theta)}\,\frac{d\theta}{2\pi}.
$$

The infimum of the equal-prior binary error is $(1-\sqrt{1-e^{-D^2/2}})/2$. The infimum of worst-case error on a full additive ladder of difference group $d\mathbb Z$ is **$1-A_D^2$**. Both are strictly positive. Neither is reached by any normal seed, including with a retained partner. The whole-ladder statement allows missing early labels as in [47S](alltotals-proof.md). It does not assert that every prior or finite list has these risks.

## 1 · Simulate the unknown shift on a different input

Let $a$ be the incident mode, $e$ the vacuum, with annihilation convention $(Q+iP)/\sqrt2$. The transmitted observable is

$$
c=\sqrt\eta(a+q/\sqrt2)+\sqrt{1-\eta}\,e.
$$

Equivalently feed the **unshifted** seed and a coherent state of position $\sqrt{\eta/(1-\eta)}\,q$ to the mixer. The transmitted system and memory have identical joint state by displacement covariance. The other output differs and must stay inaccessible. This is an application of the [environment comparison](lostdial-protocol.md). Processing a known seed together with the unknown coherent state can only implement a measurement on that state. The two coherent states separated by $D$ have inner product $e^{-D^2/4}$, giving the binary Helstrom bound.

## 2 · The exact minimax success on the coherent lattice

In momentum space the coherent translations are $e^{-imDp}\pi^{-1/4}e^{-p^2/2}$. Fold $Dp$ modulo $2\pi$ as in [47T](foldedruler-proof.md). On the closed span for integer $m$ these vectors are isometrically represented by $\phi_m=U^m\sqrt{w_D}$ in $L^2(d\theta/(2\pi))$, where $U$ multiplies by $e^{-i\theta}$. This follows by equality of Gram matrices. Fourier transformation of the Gaussian gives

$$
w_D(\theta)=\frac{2\sqrt\pi}{D}\sum_{\ell\in\mathbb Z}
 e^{-(\theta+2\pi\ell)^2/D^2}.
$$

It has mean one, positive minimum and finite maximum, so the span is the full circle space. Projecting onto $U^m1$ gives success $A_D^2$ at every label. Reassign unused labels arbitrarily. Strict concavity gives $A_D<1$ since $w_D$ is nonconstant.

**Upper bound without a uniform prior on the integers.** On any orbit $\rho_m=W^m\rho_0W^{-m}$ of a unitary $W$, suppose a decision measurement $(M_j)$ succeeds with probability at least $s$ on arbitrarily long consecutive blocks of allowed integers. Set unused effects to zero. For a block $I$ average the centered effects

$$
F_j^{I}=\frac1{|I|}\sum_{m\in I}W^{-m} M_{j+m} W^m .
$$

Take a common ultraweak limit along growing blocks, by compactness of the bounded effects in the product topology. Finite partial sums remain at most identity. Translating a block by one changes just two end terms, so $F_j=W^j F_0W^{-j}$, and $\operatorname{Tr}\rho_0 F_0\ge s$. This argument works on the simulated **output** also. Output $W$ is translation by $\sqrt\eta\,d$ on the transmitted mode. The simulation intertwines input and output shifts, so pulling the limiting effects back to the coherent span gives the same covariance under $U$. An additive set with difference group $d\mathbb Z$ contains such blocks by replacing one summand at a time.

For any such covariant family on the circle write its central effect as $\sum_l |v_l\rangle\langle v_l|$ using columns of its positive square root. For any bounded $f$, Parseval and the total-effect inequality give

$$
\int |f|^2\sum_l |v_l|^2\,\frac{d\theta}{2\pi}
=\sum_{j,l}|\langle U^j v_l,f\rangle|^2\le \|f\|^2 .
$$

Thus the pointwise vector $v(\theta)$ has norm at most one a.e. Success at zero is the squared norm of its integral against $\sqrt{w_D}$, at most $A_D^2$. Equality forces a fixed unit vector a.e. by equality in the triangle inequality and positivity of the weight. Equivalently the central effect **must** be $|1\rangle\langle1|$ and the other effects the Fourier projections. This includes limiting measurements that could have lost probability at infinity.

## 3 · Approach both limits

Use two-mode squeezed vacuum of mean excitation $n$ in each of $a,b$ with retained $b$. It obeys $(a-\lambda b^\dagger)|\psi\rangle=0$, $\lambda=\sqrt{n/(1+n)}$. Use the [Takeoka–Wilde transformation, Eqs. (42)–(44)](https://arxiv.org/pdf/1611.09165#page=6) to extract

$$
s=\frac{c-\sqrt\eta\,\lambda b^\dagger}{\sqrt{1-\eta\lambda^2}}.
$$

This mode is canonical and annihilates the unshifted input after expressing it back in input coordinates. For every shift it is exactly coherent, with spacing

$$
D_n=d\sqrt{\eta(n+1)/(1+(1-\eta)n)}\longrightarrow D.
$$

Measure the binary or ladder optimum on this mode. The success converges by continuity of the overlap and of the uniformly convergent Fourier series locally at $D>0$. This is an achievable sequence. We have not optimized the finite-$n$ protocol.

## 4 · Why equality is unavailable at finite resources

Purify any fixed seed and include its purifying system in the receiver. If the simulation output distinguishes two orthogonal environment inputs $f,g$ perfectly, then for the joint pure outputs the matrix element of every operator on the discarded port between them vanishes. Indeed the effect for $f$ acts as identity on one and zero on the other and commutes with all discarded-port operators. For a Weyl displacement on that port the matrix element factors as

$$
\chi_{\rm seed}(-\sqrt{1-\eta}\,\xi)
\langle f|D_{\rm Weyl}(\sqrt\eta\,\xi)|g\rangle .
$$

The seed characteristic function is continuous and one at the origin. The second factor would therefore have to vanish in a neighborhood of zero.

* Binary equality would require perfect identification of the two eigenvectors of the difference of the two environment projectors. This follows by maximizing the trace against an effect on its positive and negative eigenspaces. These eigenvectors are finite coherent superpositions. Their Weyl cross element is real analytic in both real coordinates and cannot vanish identically. The Weyl orbit of a nonzero vector spans the oscillator space by irreducibility.
* Ladder equality would give **actual output effects** after block averaging whose pullbacks are the Fourier projections. Hence they must perfectly distinguish the Fourier basis vectors on the environment span. In momentum coordinates the zeroth and first such vectors are $\pi^{-1/4}e^{-p^2/2}/\sqrt{w_D(Dp)}$ and its translate by one step, meaning multiplication by $e^{-iDp}$. Their cross element under a position translation is entire in that translation since the weight is bounded by a multiple of a Gaussian. It equals one at the shift that undoes their separation. It cannot vanish near zero.

These contradictions hold for any normal seed. Even a sequence of bounded mean excitation cannot approach equality. The reduced oscillator states form a trace-norm compact set by the uniform number tail bound. Take a converging subsequence and canonical purifications on one fixed extra oscillator, converging in vector norm by continuity of the operator square root from trace to Hilbert–Schmidt norm. All original measurements can be simulated on these purifications by actions on the retained memory. A common ultraweak limit of the effects then attains the bound for each fixed allowed input, with any missing effect reassigned. That contradicts the preceding argument.

**Controls.** At $\eta=0$ only the memory and a blank remain. At $\eta=1$ the perfect [47T ruler](foldedruler.md) works at finite energy. If both outgoing ports are recovered, undo the beam splitter and use that same ruler for any $\eta$. The bound relies on independent vacuum, a single shifted mode and loss before any further encoding. It is a limit on a channel, with the quantum measurement law assumed.
