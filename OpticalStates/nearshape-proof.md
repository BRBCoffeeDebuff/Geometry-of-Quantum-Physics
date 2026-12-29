# 41L · A sharp local stability estimate for a traveling quantum

[Reader](nearshape.md) · [Prior work](nearshape-protocol.md) · [Checks](nearshape-check.md)

## Result

Take the measured diagonal streams, linear spectrum, filled reference and arbitrary number-preserving free one-body preparation of [41K](whichwave-proof.md). For a normalized single-wave target $g$, let $F$ be the supremum of its squared overlap with any such Slater state. Let $P$ be the largest squared overlap with a single-stream pulse
$$
 e^{i\phi}\,2\tau\sqrt{k}\,e^{-(\tau-it)k},\qquad \tau>0,\quad t\in\mathbb R .
$$
The test projects the **whole** output on the specified wave with reference spectators. If a preparation has probability at least $1-\epsilon$ of passing, then
$$
 \boxed{\qquad 0\le\epsilon\le4/81\quad\Longrightarrow\quad
       1-P\le 3(1-F)\le3\epsilon .\qquad}
$$
The threshold $4/81$ is sufficient. We do not claim that it is necessary. The coefficient 3 is optimal even as $\epsilon\to0$. Any mixture of free preparations has success bounded by $F$ by linearity. The theorem is about the **target**, with a freely chosen time and width. It neither selects those parameters nor constrains unmeasured excitations by a marginal click.

## 1. Which vector to center

For each stream the particle-vacancy kernel $g_a(l+r)/\sqrt{l+r}$ is a complex symmetric Hankel kernel. The sum of their squared Hilbert–Schmidt norms is one. In the Laguerre basis of 41K §5 a stream with wave coefficients $c_n$, $n\ge1$, has matrix $H_{ij}=c_{1+i+j}/\sqrt{1+i+j}$, $i,j\ge0$. The normalized wave modes there are complete by completeness of the Laguerre polynomials in the weight $x e^{-x}$. Equivalently, orthogonality to every polynomial annihilates a Laplace transform and all its derivatives near zero.

Since $F>1/2$, [41K §4](whichwave-proof.md) gives $F=\sigma^2$ for the largest singular value $\sigma$ of the direct sum. It is simple and in just one stream by the unit norm. There is a unit vector $f$ in this stream with
$$
 H\bar f=\sigma f,\qquad |\langle H,f\otimes f\rangle|=\sigma .
$$
Indeed complex conjugation exchanges the left and right singular equations of a symmetric matrix. Simplicity identifies the two directions and a phase fixes the sign. The argument holds for compact operators. We use the Hilbert–Schmidt inner product, or equivalently vectorize the two slots without conjugating the entries of the tensor.

Identify $f$ with its power series in the disk. Write $\Pi$ for the orthogonal projection onto the constant anti-diagonals, averaging the entries with equal $i+j$. Then
$$
 I=\|\Pi(f\otimes f)\|^2
   =\sum_{n\ge0}\frac{|[z^n]f(z)^2|^2}{n+1}
   =\int_{\mathbb D}|f|^4\,\frac{dA}{\pi},\qquad I\ge F.
$$
The last inequality follows by pairing with $H$ of norm at most one. The equalities follow from orthogonality of monomials. They extend from polynomial truncations by the projection bound.

A normalized geometric sequence $k_w=(1-|w|^2)^{1/2}(1,\bar w,\bar w^2,\ldots)$ becomes an exponential orbital by the Laguerre generating function. Its tensor square is the stated pulse in that stream. Let
$$
 M=\max_{w\in\mathbb D}|\langle k_w,f\rangle|^2
   =\max_w(1-|w|^2)|f(w)|^2,\qquad t=1-M .
$$
Here $t$ denotes a dimensionless defect, distinct from the arrival time above. Normalized evaluations vanish at the boundary by polynomial approximation and the unit norm of $k_w$, so the maximum is attained. By [Kulikov, Theorem 3.1](https://arxiv.org/pdf/2203.12349#page=6) the hyperbolic area, normalized by $\pi$, above level $s$ of the weighted evaluation is at most $1/s-1$. Layer integration gives
$$
 I\le \int_0^M 2s(1/s-1)\,ds=1-t^2.
$$
Thus $t\le\sqrt{\epsilon}\le2/9$. Only this initial localization uses the superlevel theorem.

## 2. A coefficient estimate at the maximizing clock

Recenter the maximizing point at zero by a disk automorphism $\psi$ and replace the analytic function by $(\psi')^{1/2} f\circ\psi$ up to phase. The boundary norm is preserved by change of angle, $I$ by change of area, and $M$ by the automorphism identity. The resulting series is $a+h$, where $a=\sqrt M$ and $h$ starts at degree 2 because the first derivative of the weighted evaluation vanishes at its interior maximum. Thus $\sum_{n\ge2}|h_n|^2=t$. We claim
$$
 I-M^2\ \le\ \tfrac23(1-M^2).
$$
Let $T=\sum_{n\ge3}|h_n|^2$ and $U_n=\sum_{i+j=n,\ i,j\ge2}h_i h_j$. The degree 2 contribution to $I-M^2$ is $4M|h_2|^2/3$. For $n\ge3$, split the weight $n+1=7/2+(n-5/2)$ using Cauchy–Schwarz to obtain
$$
 \frac{|2ah_n+U_n|^2}{n+1}
 \le\frac{8M}{7}|h_n|^2+\frac{|U_n|^2}{n-5/2}.
$$
The last numerator is zero at 3. For $n\ge4$ it is at most $(n-3)\sum_{i+j=n,\ i,j\ge2}|h_i h_j|^2$. The resulting multiplier is $2/3$ at degree 4 and at most one thereafter. Summing gives
$$
 \begin{aligned}
 I-M^2&\le\tfrac43 Mt-\tfrac4{21}MT+t^2-\tfrac13(t-T)^2\\
 &=\tfrac43 Mt+\tfrac23t^2+
      \left(\tfrac23 t-\tfrac4{21} M\right)T-\tfrac13 T^2
 \le\tfrac23(1-M^2).
 \end{aligned}
$$
The sign in the last line is precisely where $t\le2/9$ suffices. All these norms are dimensionless.

## 3. Transferring the bound to the wave

Return to the original chart. Put $e=k_w\otimes k_w$ at the maximizing $w$. It already lies in the Hankel subspace. The projection $\Pi(f\otimes f)$ has component of **modulus** $M$ along $e$ and squared orthogonal remainder $I-M^2$. With $p=|\langle H,e\rangle|^2\le P$, Cauchy–Schwarz gives
$$
 \begin{aligned}
 \sigma &\le \sqrt p\,M+\sqrt{1-p}\sqrt{I-M^2}\\
 &\le\sqrt{p+\tfrac23(1-p)}
       \sqrt{M^2+\tfrac32(I-M^2)}
 \le\sqrt{(2+p)/3}.
 \end{aligned}
$$
This proves the result. No constant depends on a truncation, channel count, or a preferred arrival time. Applying a triangle inequality between three states instead would lose the coefficient.

## 4. Why the factor cannot be reduced

Use one stream with $g=\sqrt{1-d}\,g_1+e^{i\varphi}\sqrt d\,g_3$ in the basis of 41K. Write $a=\sqrt{1-d}$, $b=\sqrt{d/3}$. The only nonzero matrix entries are $H_{00}=a$ and $H_{02}=H_{11}=H_{20}=e^{i\varphi}b$. A diagonal rephasing removes $\varphi$. Hence
$$
 F=\left[\frac{a+\sqrt{a^2+4b^2}}2\right]^2=1-d/3+O(d^2).
$$
Maximizing over the argument of $w$ leaves the template overlap amplitude $(1-x)(a+3bx)$ for $x=|w|^2$. If $0\le d\le1/4$ then $3b\le a$ and the maximum is $a$. Thus $1-P=d$ and $(1-P)/(1-F)\to3$. Changing the sign or phase cannot remove this limit.

## 5. Information lost by a window

For a frequency projection $B$ and two normalized wave states $u,v$ with detected masses $x,y$ and conditional squared overlap $C$, their true squared overlap lies between
$$
 \left(\sqrt{xyC}-\sqrt{(1-x)(1-y)}\right)_+^2
 \quad\text{and}\quad
 \left(\sqrt{xyC}+\sqrt{(1-x)(1-y)}\right)^2 .
$$
This follows by separating the unseen amplitudes and applying Cauchy–Schwarz. It needs the masses and the one-wave assumption. The orthogonal pair $g_1,g_3$ has conditional overlap approaching one on a band shrinking to zero, since both start proportional to $\sqrt k$. For $g_3$ alone $P=\max_x3x^2(1-x)^2=3/16$ and $F=1/3$. Renormalizing only the accepted band can therefore suggest arbitrarily good agreement with an entirely false global description.
