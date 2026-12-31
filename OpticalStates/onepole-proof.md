# 41A · Equality in the harmonic filling bound

[Reader](onepole.md) · [Screen](onepole-protocol.md) · [Finite drive, checks and test](onepole-check.md)

## Claim and scope

Take $m\ge2$ free complex fermion channels on the real time line. Fill every negative frequency, leave every positive frequency empty and use frequencies with propagation $e^{-ikt}$. Let $U(t)$ be a prescribed pointwise unitary with determinant one. Assume it is smooth on the compactified line, or continuous and piecewise smooth there with bounded one-sided derivatives. This is time-local multiplication on one-particle waves. It does not assert a local implementation of a global number measurement. We use the ideal filled reference $F$ and the pure transformed Slater state $\Psi$.

Extend each entry of $U$ harmonically into a disk using a conformal boundary chart. Write this extension as $W$ and put
$$
 S=\frac{1}{4\pi}\int_{\mathbb D}\|\nabla W\|_F^2\,dA,\qquad p=1-|\langle F|\Psi\rangle|^2.
$$
The norm sums squared absolute values over all matrix entries and both coordinates. **Then $S\ge p$.** Equality at $0<p\le1$ holds exactly for the following drives in constant input and output frames, with identity on the remaining channels,
$$
 \begin{pmatrix}
 \sqrt{1-p}&\sqrt p\, B(t)\\
 -\sqrt p\,\overline{B(t)}&\sqrt{1-p}
 \end{pmatrix},
 \qquad B(t)=e^{i\gamma}\frac{\tau-i(t-t_0)}{\tau+i(t-t_0)},\qquad \tau>0 .
$$
The constant frames respect the total determinant. At $p=0$ only constant drives attain zero. One may normalize the asymptotic mixer to identity by right multiplication by a constant, without changing the output state. At $p=1$ the matrix is diagonal with opposite turns after a fixed swap. The transferred particle and the vacancy have matching time densities. The classification concerns all equality cases in this free model. It is assembled from established ingredients in the [prior comparison](onepole-protocol.md).

## 1. A continuous time line, with no spectral gap

Use $z=e^{-i\theta}=(\tau_*-it)/(\tau_*+it)$ with **arbitrary** chart width $\tau_*>0$. With measure $d\theta/(2\pi)$ on the circle, the functions
$$
 g_j(t)=\frac{\sqrt{\tau_*/\pi}}{\tau_*+it}\,z^j,\qquad j\in\mathbb Z
$$
are an orthonormal basis in $dt$. The squared prefactor is the Jacobian. For $j\ge0$ their only pole is in the upper half-plane, so the transform against $e^{ikt}$ has support on $k\ge0$. For $j<0$ cancellation leaves only a lower pole. Completeness gives exactly the two frequency subspaces. Multiplication by the matrix intertwines with multiplication by its symbol on the circle. These are coordinates on a continuous spectrum. The labels $j$ are **not** physical energies on the line.

Write $U(z)=\sum_n U_n z^n$. The harmonic extension multiplies mode $n$ by $r^{|n|}$. It uniquely minimizes the gradient cost among unconstrained matrix fillings by integration by parts against any zero-boundary perturbation. It need not be unitary inside the disk. The cost is conformally invariant since the two derivative scale factors cancel the area Jacobian in two dimensions. Direct integration gives
$$
 S=\tfrac12\sum_n |n|\,\|U_n\|_F^2 .
$$
If $P_\pm$ project onto positive and negative frequencies, set $K_+=P_+UP_-$ and $K_-=P_-UP_+$. In the chart their block matrices indexed by $i,j\ge0$ have entries $U_{\pm(1+i+j)}$. Their squared Hilbert–Schmidt norms count, respectively, the mean number of particles and holes, by applying the occupied and empty projectors to outgoing levels. A given harmonic $n$ occurs $|n|$ times. Their difference is the winding of the determinant by integrating the trace of the logarithmic derivative. It vanishes here. Both means therefore equal $S$. These summability conditions also ensure implementability in the filled representation. Piecewise smooth cases follow by the same Fourier sums, or by smooth approximation in the first derivative norm.

The net charge has no fluctuations for this number-conserving transformation. Its fixed value is zero, as follows from the index or the paired-rotation construction in [40Z](quiet-proof.md). Thus an occupation record different from the reference contains at least one particle and one hole. This proves $S\ge p$. It uses the quantum meaning of the reference projection. It cannot derive that probability postulate from the surface alone.

## 2. Why equality forces a shared clock

Equality requires at most one particle and at most one hole, with nonzero probability of one if $p>0$. For a Slater state the two-mode occupied probability in an eigenbasis of $K_+K_+^\dagger$ is the product of the two eigenvalues by the two-by-two determinant rule. Hence only one can be positive. The same reasoning applies to holes. Each crossing block has rank one and squared singular value $p$. Non-Slater superpositions need not obey this inference.

A nonzero rank-one block Hankel matrix $[U_{1+i+j}]$ has
$$
 U_n=a^{n-1}P,\qquad n\ge1,\quad |a|<1,\quad \operatorname{rank}P=1.
$$
Indeed shifting the output block rows down the sequence gives exactly the columns shifted one step in their indices. Thus the one-dimensional range is invariant under the left shift on square-summable block sequences. Its nonzero spanning vector has entries $a^i u$. Reading each column from its first block proves the formula, including $a=0$. The negative block yields $U_{-n}=b^{n-1}N$ in the same way. Therefore
$$
 U(z)=U_0+\frac{zP}{1-a z}+\frac{N}{z-b}.
$$
There are exactly two poles on the Riemann sphere, one exterior ($1/a$, interpreted as infinity if $a=0$) and one interior ($b$). Both are genuine.

Here the pointwise determinant constraint does extra work. The reflected rational matrix $U^\sharp(z)=U(1/\bar z)^\dagger$ agrees with $U^{-1}$ on the circle, hence everywhere as a rational identity. Because $\det U=1$, this inverse is the adjugate. It can have poles only where $U$ does. Reflection exchanges inside and outside, so the two pole sets coincide and $b=\bar a$. A zero **winding** of a variable determinant would be insufficient.

Make the disk automorphism $w=(z-b)/(1-\bar b z)$. The poles move to zero and infinity. The matrix has only harmonics $-1,0,1$ in $w$. On the original line $w$ is the displayed $B(t)$ for some center, width and phase, by the elementary real-line form of a disk automorphism. Equivalently factor its single zero and conjugate pole. The new coordinates preserve the frequency split by the same basis argument as above with translated center. Both $p$ and $S$ are unchanged.

## 3. Recovering the whole drive

In the $w$ chart a fictitious half-step ladder has dimensionless mean energy $\tfrac12\sum n^2\|U_n^{(w)}\|_F^2=S=p$, since only first harmonics occur. [40Z](quiet-proof.md) applies to these coordinates. It gives a vacuum plus one adjacent particle-hole transfer between orthogonal channel directions $u,v$. No physical gap was assumed on the line. The corresponding two-by-two drive in the claim realizes exactly that state for the correct phase. In the corresponding frame its only occupied-empty rotation mixes the highest filled mode of $v$ and the lowest empty mode of $u$. All other pairs are fully occupied or empty. Its cost and departure probability are both $p$.

If two multiplication unitaries give the same filled state up to phase, their occupied subspaces agree. Their quotient maps the negative subspace **onto** itself, hence also maps its orthogonal complement onto itself. Both crossing blocks of the quotient vanish. Reading their first rows shows every nonconstant Fourier coefficient vanishes. This proves uniqueness up to a constant right frame and proves the converse. Translation and chart width are free. Conditional on a full transfer the two time densities are
$$
 |g_0(t)|^2=|g_{-1}(t)|^2=\frac{\tau}{\pi[(t-t_0)^2+\tau^2]}
$$
in the adapted basis. A reference check on the entire sea still differs from a local detector reading as shown in [40Z](quiet-check.md).

## 4. Necessary assumptions and energy

Take distinct degree-one disk factors $B_1,B_2$. The diagonal drive $\operatorname{diag}(B_1,\bar B_2)$ has net winding zero and gives $S=p=1$ with different clocks. It violates the constant determinant premise. Compensating by an additional channel carrying $\bar B_1 B_2$ restores determinant one and costs positive stretching since the extra function is nonconstant. Independent turns on two pairs give $S=2$ even though $p=1$. The identity gives both quantities zero. No nonconstant rational optimum can be identical to a constant matrix on an open arc. Thus a strictly finite drive cannot attain equality at $p>0$.

Actual energy on the open line, when finite, is
$$
 \mathcal E=\frac{\hbar}{4\pi}\int_{\mathbb R}\|\partial_t U\|_F^2dt .
$$
Subtract the common static part. For the unitary frequency transform the scattering kernel is $\widehat U(k-l)/\sqrt{2\pi}$. At positive shift $s$ the transmitted particle energies integrated over all crossing pairs give $\int_0^s k\,dk=s^2/2$. Negative shifts give the analogous vacancy integral. Plancherel proves the formula. The optimum has $\mathcal E=\hbar p/\tau$. Stretching its clock reduces this energy arbitrarily while $S=p$ stays fixed. The cost is dimensionless. Multiplying it by an action unit would import the conversion we are still trying to explain.
