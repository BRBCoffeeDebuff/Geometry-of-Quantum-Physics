# 37J · A sharp energy counterexample and three ways to remove it

[Picture and conclusion](forms.md) · [Literature and frozen test](forms-protocol.md) · [Independent computations](forms-check.md)

## Question

Use the one-mode optical representation of [36V](latent.md) or ordinary oscillator quantum mechanics. Work in $\ell^2(\mathbb N_0)$ with number basis $e_n$, $Ne_n=ne_n$. Oscillator occupations are coordinates in this representation. Assigning physical energy to them is the question. Let $E_*>0$ joules be the independently calibrated mean energy above blank for coherent amplitude of modulus one. Use $E_*$ as the energy unit. For a positive self-adjoint $H$ write

$$
q_H(x)=\|H^{1/2}x\|^2,\qquad Q_H=D(H^{1/2}).
$$

This is the mean spectral energy on a unit vector. Finite mean requires $x\in Q_H$. Finite second moment requires $x\in D(H)$, a stronger condition. Assume for every complex $z$ that

$$
|z\rangle=e^{-|z|^2/2}f(z),\qquad
f(z)=\sum_{n\ge0}z^ne_n/\sqrt{n!},\qquad q_H(|z\rangle)=|z|^2. \tag{1}
$$

The candidate $H$ acts on the optical Hilbert space itself. Sharp means its measurement is the spectral projection measure of $H$. A sharp pad measurement after a coupling to extra modes can induce an unsharp measurement on this input space.

## Exactly what all the means imply

**Lemma.** Equation (1) is equivalent to $Q_N\subseteq Q_H$ and $q_H=q_N$ on $Q_N$. The inclusion can be strict.

For the forward direction set $A=H^{1/2}$. The vector $Af(z)$ is locally bounded by (1). For test vectors $v\in D(A)$ its scalar pairing with $v$ equals the pairing of $f(z)$ with $Av$, hence is entire. Density and the [weak holomorphy criterion](forms-protocol.md) give vector holomorphy. Equivalently approximate arbitrary test vectors on each compact set and apply Cauchy's formula. The pair $(f(z),Af(z))$ lies in the closed graph of $A$. So do its Taylor coefficients, proving $e_n\in Q_H$ and giving the power series with coefficients $Ae_n/\sqrt{n!}$. Comparing coefficients of $\bar z^m z^n$ in

$$
\|Af(z)\|^2=|z|^2e^{|z|^2}
$$

gives $\langle Ae_m,Ae_n\rangle=n\delta_{mn}$. One can isolate each difference $n-m$ by angular Fourier coefficients and then each degree by radial powers. On finite sequences the two forms now agree. Truncations of any vector of $Q_N$ are Cauchy in the norm squared $\|x\|^2+q_N(x)$ and hence in the corresponding $H$ norm. Closedness gives the inclusion and equality asserted. The converse follows since all coherent states belong to $Q_N$.

Knowing the form on finite sequences is different from knowing the action of the operator on those sequences. The latter would determine $N$ because its restriction there is essentially self-adjoint. A finite-dimensional oscillator truncation has no such domain distinction. A fixed coherent circle alone also loses radial information. For example at $|z|=1$, add $c$ at level 1 and subtract $2c$ at level 2 for $0<c<1$, leaving other levels unchanged. Those Poisson weights are in ratio two to one. The vacuum and circle means are unchanged.

## Counterexample on the very same Hilbert space

Put $w_0=0$ and $w_n=1/n$ for $n\ge1$. Then $\sum|w_n|^2=\pi^2/6$ but $\sum n|w_n|^2=\infty$. Define

$$
Q=Q_N\ \dotplus\ \mathbb C w,\qquad
q(x+c w)=q_N(x)+|c|^2. \tag{2}
$$

This is an algebraic direct sum with unique coordinates. The vector $w$ already belongs to the original Hilbert space. No extra mode has been added. The form is dense, nonnegative and closed. Indeed a form-norm Cauchy sequence has $c$ Cauchy by (2), $x$ Cauchy in Hilbert norm by subtraction, and $N^{1/2}x$ Cauchy by (2). Completeness of $Q_N$ gives its limit in $Q$. The [closed form representation theorem](forms-protocol.md) produces a unique positive self-adjoint $H_{\rm ext}$. It has the same unique zero-energy ray $e_0$, satisfies (1), and differs from $N$ because the form domains differ. This extends the **form**. It is not a second self-adjoint extension of the number operator on finite sequences.

Every $e_n$, $n\ge1$, has mean $n$ and infinite second moment under $H_{\rm ext}$. If $e_n\in D(H_{\rm ext})$, testing the form against all finite sequences forces $H_{\rm ext}e_n=n e_n$. Testing against $w$ instead gives zero by construction, while $\langle w,n e_n\rangle=1$. This is a contradiction. In fact $q(w)/\|w\|^2=6/\pi^2<1$. Since $w$ is orthogonal to the vacuum, some spectrum lies strictly between 0 and 1. Compactness of the resolvent below shows that these are discrete energies.

## A bounded difference

For $s>0$ write $D_s=(N+sI)^{-1}$ and $u_s=w-sD_s w$, with $(u_s)_n=1/(n+s)$ for $n\ge1$ and zero on the vacuum. The exact formula is

$$
(H_{\rm ext}+sI)^{-1}
=D_s+\frac{|u_s\rangle\langle u_s|}{d_s},
\qquad d_s=1+s\sum_{k\ge1}\frac{1}{k(k+s)}. \tag{3}
$$

For right side $h$, solve the form equation $q(v,x+c w)+s\langle v,x+c w\rangle=\langle v,h\rangle$ for all $v\in Q$, using the polarized form with inner product linear in the second argument. Testing in $Q_N$ gives $x=D_s(h-sc w)$. Testing with $w$ gives $c=\langle u_s,h\rangle/d_s$. Both operators on the right of (3) are compact. At $s=1$ the series telescopes and $d_1=2$. In state $e_1$ the mean of the score $1/(1+Y)$ is $1/2+1/8=5/8$ instead of $1/2$. Here $Y$ is the actual spectral reading in units $E_*$. Thus the distinction is visible even on familiar finite-occupation inputs.

## What extra premise works?

1. **Finite second moment on one faithful mixture, for a sharp observable satisfying (1).** Use a diagonal mixture with positive weight on every number, for example a phase-randomized coherent wave at any positive brightness. Its finite second moment implies $e_n\in D(H)$ for every $n$ by positivity. The lemma tested against the basis now gives $He_n=n e_n$. Self-adjointness implies $H=N$. This needs no numerical value for that second moment. Finite samples cannot prove finiteness.
2. **Phase invariance of the entire energy law.** If every spectral projection of $H$ commutes with every phase turn $e^{i\theta N}$, it is diagonal in this nondegenerate basis. Each basis ray then has a deterministic energy, fixed to $n$ by the lemma. It also suffices that the full form domain and form be invariant, by uniqueness of the associated operator. Invariance of just the means in (1) is already built in and is insufficient. This argument does not identify separate modes in a degenerate phase sector.
3. **One bounded average, even for an unsharp report.** Suppose a fixed positive operator valued measure of nonnegative $Y$ has the means in (1). Phase averaging at every brightness $\lambda$ gives
   $$\sum_n m_n\lambda^n/n!=\lambda e^\lambda,$$
   where $m_n$ are the mean readings on $e_n$. For unbounded readings this follows by first truncating and using monotone convergence. Positivity and finite means give convergence and $m_n=n$ by coefficient comparison. For any single fixed positive brightness let $p_n$ be its Poisson probabilities. Then
   $$
   \mathbb E[1/(1+Y)]-\sum_n p_n/(1+n)
   =\sum_n p_n\,\mathbb E_n\frac{(Y-n)^2}{(1+n)^2(1+Y)}\ge0.
   $$
   Subtract the tangent line to $1/(1+y)$ at $y=n$ to check the identity. Equality forces the exact label on every row. Positivity of each event and its complement then forces the usual number measurement on all inputs as in [37G](ports-proof.md). This argument uses only phase-averaged means as a function of brightness and one additional average. A finite second moment without sharpness does not suffice, as shown by [even rounding](steps.md).

These are alternative sufficient conditions. None follows from knowing the classical mean alone. The calibration gives $E_*/\omega$ as an action for this mode. It does not fix a numerical constant by geometry, identify that action across different physical systems, tie an arbitrary meter to the generator of time evolution or specify where a receiver stores its energy.
