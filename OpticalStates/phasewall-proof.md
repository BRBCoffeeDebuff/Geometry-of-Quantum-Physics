# An off-diagonal number moment survives a final passive change of basis

[Reader](phasewall.md) · [Checks](phasewall-check.md) · [Literature and protocol](phasewall-protocol.md)

Let $f_j=(1,e^{\mathrm{i}\phi_j},e^{2\mathrm{i}\phi_j})/\sqrt3$, $\phi_j=2\pi j/3$. Fix one switch. The other is a passive rephasing. For a receiver isometry $W$ let $P_j$ project onto states with both photons in receiving group $j$. Write $F=\sum_j\|P_j W f_j\|^2/3$. The three input probes are orthonormal. We prove $F\le 1-1/54$ for the [single-phase architecture](phasewall-protocol.md).

### A quantity that cannot disappear

For each intermediate mode $m$ compress its number operator divided by two to the three propagated probes immediately before the phase layer. Denote the resulting matrix by $B_m$. The phase layer preserves the whole matrix because it commutes with occupation. With $\operatorname{off}$ denoting removal of the diagonal, set $L=\sum_m\|\operatorname{off} B_m\|_{\rm F}$ in Frobenius norm.

The input two-dimensional one-particle plane has squared projection $s_m$ on mode $m$, with $\sum_m s_m=2$. A nonzero projected row defines one unit direction $u_m$ on the qubit Bloch sphere. On the symmetric square of the input plane the normalized occupation compresses to
$$
s_m(I+u_m\cdot J)/2,\qquad
J_a=(\sigma_a\otimes I+I\otimes\sigma_a)/2
$$
where $\sigma_a$ are Pauli matrices. The eigenvalues of $u\cdot J$ are $1,0,-1$. Directly,
$$
\langle f_j,J f_j\rangle=(2\sqrt2/3)(\cos\phi_j,\sin\phi_j,0).
$$
Hence the squared off-diagonal norm is $s_m^2[2-(4/3)(1-u_{m,z}^2)]/4\ge s_m^2/6$. Summing norms gives $L\ge\sqrt{2/3}$, regardless of mode count.

### What nearly whole routing would require

Transport the intermediate number operators divided by two through the final passive unitary. The resulting $D_m$ are positive one-body operators summing to identity on the two-particle space. Each one can change the mode of at most one photon. Between two distinct whole groups $P_j D_m P_k=0$. With $X$ the isometry of the three output probes and $Y$ its columns projected individually onto their desired groups, $B_m=X^\dagger D_m X$ and $Y^\dagger D_m Y$ is diagonal. Therefore
$$
L\le\sum_m\|X^\dagger D_m X-Y^\dagger D_m Y\|_{\rm F}
\le(\|X\|_{\rm F}+\|Y\|_{\rm F})\|X-Y\|_{\rm F}\le 6\sqrt{1-F}.
$$
Subtract in two terms, factor $D_m$ through its square root and use Cauchy–Schwarz in $m$. Combining proves the bound. Iterating a single **unchanged** diagonal plate is still one plate. Passive mixing between plates changes the argument.

### Returning to the six original phases

Put $x=3/4,y=\sqrt6/4,z=1/4$. Write $M_j=W^\dagger P_j W$ and $M_?=I-\sum_j M_j$ for failures to deliver a whole pair. The success operators $R_j$ are the average of the signal density matrix times the correct sign indicator. With
$$
Y_*=\tfrac12\operatorname{diag}(x^2,y^2,z^2)+\tfrac13\operatorname{diag}(xy,xy+yz,yz),
$$
the difference $Y_*-R_j$ is, after removing the phases of $f_j$, a three-vertex path Laplacian with neighboring weights $xy/3,yz/3$. This follows by the first and second sign averages of [51Z](sixclock-proof.md). Its kernel is $f_j$ before rephasing. Its least positive eigenvalue is
$$
\lambda=(xy+yz-\sqrt{(xy)^2-xy\,yz+(yz)^2})/3=(4-\sqrt7)\sqrt6/48 .
$$
Each diagonal entry of $Y_*$ is at least $\lambda$. Since $\operatorname{tr}Y_*=1/2+\sqrt6/6$, the shortfall from the ideal obeys
$$
\operatorname{tr}Y_*-\sum_j\operatorname{tr}(R_jM_j)
\ge\lambda\bigl[\operatorname{tr} M_?+\sum_j\operatorname{tr}((I-f_j f_j^\dagger)M_j)\bigr]
=3\lambda(1-F)\ge\lambda/18 .
$$
Thus even approximate success has an obstruction, not merely exact implementation. The last step uses the single-layer hypothesis. The preceding score conversion applies to every three-group receiver.
