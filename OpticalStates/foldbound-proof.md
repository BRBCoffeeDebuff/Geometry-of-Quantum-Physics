# 43L · An error bound on the record without fitting a time map

[Guide](foldbound.md) · [Prior results](foldbound-protocol.md) · [Numerics](foldbound-check.md)

## 1. Statement

Use [43K](foldcopies-proof.md) with smooth unit phase $B$ of degree $d>0$ and excess
$$
 \Delta=\sum_{n\in\mathbb Z}|n|\,|B_n|^2-d=2\sum_{n<0}|n|\,|B_n|^2 .
$$
Let $U:S^1\to SU(q)$ be a smooth template, possibly the **ordered product** of a fixed gate sequence. Let $L=\sup_{z\ne w}\|U(z)-U(w)\|_F/|z-w|$ using the matrix Frobenius norm. For $0\le\Delta<2$ the total variation distance between the joint laws of the numbers of particles above and holes below the sea on one folded ring and on $d$ equally driven copies satisfies
$$
 d_{\rm TV}\le\min\left(1,\ L\sqrt{\frac{\Delta}{1+\sqrt{1-\Delta/2}}}\right).
 \tag{1}
$$
The blank event is included. This also applies to a return after inverse preparation with the sensitivity of the **combined** template. Products have sensitivity at most the sum by a telescoping estimate. There is no claim that a single bound on one pulse extends to an unlimited number of repeats or to the physical energy distribution. Arbitrary readouts on named frequencies do not even agree at $\Delta=0$.

An auxiliary unitary below need not act by multiplication by a circle map. This is why (1) need not imply a uniform approximation by a finite Blaschke product, a stronger statement with [known obstructions](foldbound-protocol.md).

## 2. Rotate the edge

Write $P$ for projection onto empty nonnegative Fourier modes, $Q=I-P$, and $W$ for multiplication by $B$. Set $S=PWP$ on $P\mathcal H$ and $H=QWP$. Fourier counting gives
$$
 \|H\|_2^2=\Delta/2=\delta^2,\quad
 \|PWQ\|_2^2=d+\delta^2 ,
$$
where $\|\cdot\|_2$ here is Hilbert–Schmidt. Since $\|H\|\le\delta<1$, $S^*S=I-H^*H$ is invertible. Write $S=V(I-H^*H)^{1/2}$ with $V$ an isometry on $P\mathcal H$. The trace of $I-SS^*$ is $d+\delta^2$. Subtract $\mathrm{tr}(I-S^*S)=\delta^2$ using the polar decomposition. Thus $P\mathcal H\ominus VP\mathcal H$ has dimension $d$.

For each positive singular value $s_j$ of $H$, take orthonormal right and left singular vectors $e_j,h_j$. Then $We_j=\sqrt{1-s_j^2}Ve_j+s_jh_j$. The real plane rotations sending these vectors to $Ve_j$ on the mutually orthogonal complex two-planes, identity elsewhere, define a unitary $R$. Let $W'=RW$. Its restriction to $P\mathcal H$ is $V$, including the kernel of $H$. Moreover
$$
 \|W-W'\|_2^2=4\sum_j(1-\sqrt{1-s_j^2})
 \le\frac{4\delta^2}{1+\sqrt{1-\delta^2}} . \tag{2}
$$

Set $K=P\mathcal H\ominus VP\mathcal H$. The powers $(W')^n K$ for integer $n$ are mutually orthogonal. For $n\ge0$ they lie in $P$, while negative powers lie in $Q$ because $K\perp W'P\mathcal H$. The direct sum of all powers reduces $W'$ and gives exactly $d$ bilateral shifts, each with the original polarization. The complement also reduces $P,W'$. On the part of $P$ left there, $W'$ is onto: any such vector is orthogonal to $K$, so it has a preimage in $P$ orthogonal to all the powers. Therefore the remaining part commutes with $P$. This is a possible spectator sector with no crossings. It would be unjustified to assume the isometry pure for the repaired unitary.

## 3. Pass from one-particle errors to records

Use matrix functional calculus $T=U(W)$, $T'=U(W')$, with identity on the spin factor implicit in $P,Q$. For a Laurent polynomial scalar entry $u$, the difference $u(W)-u(W')$ equals the divided difference $(u(z)-u(w))/(z-w)$ acting on the vector $W-W'$ in Hilbert–Schmidt space by the joint spectral calculus of left multiplication by $W$ and right multiplication by $W'$. These are commuting unitaries. The identity follows by telescoping both positive and negative powers. On the diagonal take the tangential derivative quotient. Smooth functions follow by Fourier approximation with uniform convergence of the first derivatives, hence of divided differences. Summing the entrywise squared norms amounts to a common spectral integral of the squared Frobenius quotient. Thus
$$
 \|T-T'\|_2\le L\|W-W'\|_2.
$$

On the shifted pieces $T'$ is the direct sum of $d$ copies of $U(z)$. The spectator factor preserves the filled and empty subspaces, hence the blank up to phase. Both $T$ and $T'$ have implementable off-diagonal blocks (smooth templates or finite shift multiplicity) and zero net relative charge by determinant one. For the relative unitary $D=T'^*T$ the blocks $PDQ,QDP$ have equal squared Hilbert–Schmidt norms. Indeed $D-I$ is compact, so $PDP$ on $P$ is Fredholm of index zero. Subtract the traces of its two defects as in §2. Hence
$$
 \|PDQ\|_2^2\le\tfrac12\|D-I\|_2^2.
$$
The probability of leaving the entire reference under $D$ is at most the expected number of particles above the edge, $\|PDQ\|_2^2$, since a nonblank neutral occupation has at least one such particle. The pure-state trace distance of the two output rays is the square root of this departure probability. Every common measurement contracts that distance. In particular the two count totals are invariant under the new occupied and empty bases, so the $T'$ law is exactly the copy law. Combining these estimates with (2) proves (1). The proof also covers a reversed sequence without choosing an implementer phase.

## 4. Sharp exponent and a failure of uniformity

Use a smooth increasing winding
$$
 \phi(t)=dt+\frac{c}{m}\sin(2dmt),\quad B=e^{-i\phi(t)},\quad |c|<1/2 ,
$$
and one-axis template $U(e^{-i\theta})=\exp(i T_x\alpha_m\cos m\theta)$ with $\alpha_m=2/\sqrt{dm}$ and $T_x=\sigma_x/2$. The template sensitivity is $L=\alpha_m m/\sqrt2$ because $|z^m-w^m|\le m|z-w|$ and the angular derivative reaches this upper bound. For copies the total variance is $1/2$ and the blank probability $e^{-1/2}$ at **every** $m$.

On the folded ring the rotation profile is $\alpha_m h_c(dmt)$, $h_c(s)=\cos(s+c\sin 2s)$. Thus its variance is exactly $2\sum_{k>0}k|(h_c)_k|^2$, independent of both $d,m$. The spin current along one axis is Gaussian, so the blank is the exponential of minus this variance. Expanding for small $c$ gives $h_c=(1-c/2)\cos s+(c/2)\cos 3s+O(c^2)$ in the smooth topology. The blank difference is $e^{-1/2}c/2+O(c^2)$.

For $m=1$ the first negative coefficient of $B$ has magnitude $|c|/2+O(|c|^3)$ at frequency $-d$. Hence $\Delta=dc^2/2+O(c^4)$. The exponent $1/2$ in (1) cannot be improved at fixed sensitivity. We have not optimized the prefactor.

For fixed $c\ne0$, the first negative mode occurs at $d(1-2m)$. Expanding the exponential in $c/m$ gives
$$
 \Delta=2d(2m-1)\frac{c^2}{4m^2}+O_d(m^{-3}) .
$$
Indeed the higher modes with index $d(1-2jm)$ have amplitudes at most $e^{|c|/m}(|c|/m)^j/j!$ by the power series. The first amplitude's correction starts at order $m^{-3}$. Hence the excess tends to zero even though the blank discrepancy is fixed at any sufficiently small nonzero $c$. The sensitivity grows as $\sqrt m$. The integrated squared angular speed of the template grows as $m$ in these units. Holding the harmonic action fixed is insufficient to guarantee uniform agreement for increasingly fast controls.
