# 40J · A limit on the signal when no steps join

[Reader](wait.md) · [Screen](wait-protocol.md) · [Reproduction and proposed test](wait-check.md)

## 1. What is actually averaged

Keep the [tag and cyclic permutation](tower-check.md) but allow **any** channel $\Phi$ on the two input states. Its output space is separable. Write $A=\Phi(|1\rangle\langle0|)$ and $d=\|A\|_2\le\|A\|_1\le1$ with Hilbert–Schmidt and trace norms. There is no covariance or stationary preparation assumption. After the channel, require the same independent free unitary $U_s=e^{-isH}$ on each copy, for a self-adjoint angular frequency generator $H$.

Choose the waits $s_i$ independently from the same probability law $\mu$ on $[0,2T]$, independent of the prepared states. Multiply the upper right tag block by the phase
$\exp[i\Omega(\sum_{i\le n}s_i-\sum_{i>n}s_i)]$ using a calibrated reference. Hold or delay the copies coherently until comparison. All actual free rotation times must be included. The reference frequency $\Omega>0$ can be chosen independently of the input.

The averaged cross block then factors as in 40I with $A$ replaced by

$$
B=\int e^{i\Omega s} U_s A U_s^\dagger\,d\mu(s).
$$

Consequently $2P(+)-1=\|B^n\|_2^2$. This is an average of **probabilities** for randomized schedules. The numerator factors before the final trace because the times are independent. A common wait instead conjugates $A^n$ by one unitary and leaves the unfiltered signal unchanged.

## 2. A bound for arbitrary spectral type

Put $\phi(u)=\int e^{-ius}\,d\mu(s)$ and let $0<w<\Omega$, $\eta=\sup_{|u|\ge w}|\phi(u)|$. Suppose the spectrum contains no $x_0,\ldots,x_n$ with

$$
|x_j-x_{j-1}-\Omega|\le w,\qquad 1\le j\le n .
$$

**Then**
$$
2P(+)-1\le\eta^2 d^{2n}\le\eta^2.
$$

Use a direct integral for $H$ with scalar control measure supported on the spectrum. The Hilbert–Schmidt kernel of $B$ is $\phi(x-y-\Omega)A(x,y)$ including all multiplicity indices. Let $K$ be the scalar integral operator with nonnegative kernel $k(x,y)=\|A(x,y)\|_2$ on the fibers. Its Hilbert–Schmidt norm is $d$.

Every path of $n$ factors in the product has at least one factor of modulus at most $\eta$, and every other multiplier has modulus at most one. Fiberwise submultiplicativity and the triangle inequality thus bound $\|B^n(x,y)\|_2$ by $\eta K^n(x,y)$. These iterated integrals are legitimate almost everywhere by Tonelli on the scalar majorant and the Hilbert–Schmidt product bound. Finally $\|K^n\|_2\le\|K\|^{n-1}\|K\|_2\le d^n$. In particular there is no factor growing with the number of possible locations of the bad step. The same proof bounds the contribution of all paths with at least one bad step even when good paths exist.

An excess forces nearby spectral points. Degenerate or continuous spectra are allowed. There is no inference of an occupied ground state or a whole spectrum, and a weak signal cannot exclude steps that the input fails to excite.

## 3. A known optimal delay law for this bound

Rescale $a=Tw$, $x=(s-T)/T$. The classical [ideal line source](wait-protocol.md) normalized to a probability has endpoint mass $1/(2\cosh a)$ at each of $x=\pm1$ and density

$$
\frac{a I_1(a\sqrt{1-x^2})}{2\cosh(a)\sqrt{1-x^2}}\qquad (-1<x<1).
$$

Its characteristic function is
$$
\phi(u)=e^{-iuT}\frac{\cosh\sqrt{a^2-(Tu)^2}}{\cosh a}.
$$

One derivation also gives a sampler. Start at a random sign, switch at the events of a Poisson process of mean $a$ over a unit interval, condition on an even total and take $s/(2T)$ to be the fraction spent at positive sign. For $2j>0$ switches the ordered uniform points partition the interval into uniform simplex spacings. The two signs mix beta laws $(j,j+1)$ and $(j+1,j)$ equally, giving a beta $(j,j)$ law. The even weights are $a^{2j}/((2j)!\cosh a)$. Summing gives the density above. For the centered transform, sum over paths returning to the starting sign. In the two-sign basis this is the ratio of traces of matrix exponentials

$$
\frac{\operatorname{tr}\exp(a\sigma_x-iuT\sigma_z)}{\operatorname{tr}\exp(a\sigma_x)} .
$$

Indeed each switch contributes $a$ in the ordered exponential expansion, each dwell contributes its signed phase, and taking the trace imposes even parity. Squaring the matrix inside the numerator gives $(a^2-(Tu)^2)I$, proving the transform. Drawing the conditional switch count directly requires no physical rejection of experimental records.

For $|u|\ge w$ the hyperbolic cosine becomes cosine. The worst amplitude is $\operatorname{sech} a$. To see the minimax property, center an arbitrary law and symmetrize it. This takes the real part of its centered transform and cannot enlarge the supremum. Call the even transform on the scaled interval $[-1,1]$ by $f$. Then $G(z)=f(\sqrt{z^2+a^2})$ is entire and even by the power series. Its exponential type is at most one since $|f(v)|\le e^{|\operatorname{Im}v|}$ and $|\sqrt{z^2+a^2}|\le|z|+a$. On the real line $|G|\le\eta$. Repeated Bernstein inequality gives $\sup_{\mathbb R}|G^{(k)}|\le\eta$. Thus $1=G(ia)\le\eta\cosh a$ by its even Taylor expansion. This proves optimality for worst out-of-band amplitude at a fixed maximum delay. It leaves open the best circuit or experiment-specific decision rule.

## 4. How a continuum passes

Use $H$ acting by multiplication by $j+x$ on a direct sum over $j$ of copies of $L^2([-h,h],dx/(2h))$, $h>0$. This generator has purely continuous spectrum. Embed each ideal output label isometrically as the constant unit function in its own band. This is a valid channel followed by an isometry. With target $\Omega=1$, the filtered shift becomes $S\otimes L_h$ for the integral kernel $L_h(x,y)=\phi(x-y)$. Thus the two-step signal is multiplied by $F_h=\|L_h^2\|_2^2\to1$ as $h\downarrow0$ by dominated convergence.

The centered kernel differs from one by at most $2T^2 h^2$ by $1-\cos u\le u^2/2$. Centering is unitary conjugation. For $T=50$ and $h=0.001$ this proves $F_h\ge(1-0.005)^4$. The [quadrature](wait-continuous.csv) gives about 0.999334.

One can even match the primary result exactly. Take the three output **labels** of the [coherent apparatus](tower-proof.md#4-two-ways-the-inference-fails), embed them in bands centered at 0, 1, 2, and retain its input map with variable $r$. No energy conservation for this new preparation is assumed. The filtered signal is $r^2 F_h/64$. Set $r=8\sqrt{W_2^{\rm target}/F_h}$. The lower bound above makes $r<1$. This is a fitted counterexample to identifiability of one scalar. It does not predict all other settings. Even without fitting, the embedded ideal channel approaches the discrete response on any fixed finite collection of bounded waits.

## 5. Broken timing assumptions

A lattice of step $b$ has $|\phi(2\pi k/b)|=1$ for every integer $k$. A transition detuned by one full turn per tick passes perfectly. More generally a finite menu of arbitrary delays has arbitrarily good recurrences by simultaneous approximation of the phases. If all active detunings are independently known to satisfy $|u|\le D$ and waits are rounded to the nearest tick with corresponding phase correction, $|\phi_{\rm grid}(u)-\phi(u)|\le Db/2$ on that range. The proof then works with $\eta+Db/2$ capped at one. An uncalibrated high-frequency tail invalidates that replacement.

If the drive continues through a wait, a time-dependent compensator can simply apply $e^{-isH_{\rm desired}}e^{isH}$ after the true free evolution. The measured delays then characterize the combination. Isolating the output evolution is a physical premise. Changing the reference sign selects opposite gaps and can erase the desired response.
