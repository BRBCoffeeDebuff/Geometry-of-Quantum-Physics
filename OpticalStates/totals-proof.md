# 41N · Fluctuations with empty and doubly occupied pairs

[Picture](totals.md) · [Comparison and literature](totals-protocol.md) · [Verification](totals-check.md)

## One bound in two forms

Work in the entire Fock space of $r\ge2$ upper and $r$ lower orthogonal modes. Denote upper and lower annihilators by $p_i,h_i$, upper count by $a$, local total by $n$. Use dimensionless angular momenta with

$$
 J_+=\sum_i p_i^\dagger h_i,\qquad J_-=J_+^\dagger,\qquad
 J_x=(J_++J_-)/2,\qquad J_y=(J_+-J_-)/(2i),\qquad J_z=a-n/2.
$$

On an empty or doubly occupied pair all three components vanish. On the two singles they act as spin one half. The [known separable qubit inequality](totals-protocol.md) has the following form for a mixture of number-preserving free fermion preparations, with any spectator modes unobserved,

$$
 t=\langle J_x^2+J_y^2-n/2\rangle
 \le(r-1)\min\{\operatorname{Var}a,\operatorname{Var}J_z\}.
$$

The proof actually works with $\operatorname{Var}(a-c n)$ for **any fixed real** $c$. The coefficient is optimal. In particular the linear score operator

$$
 H=J_x^2+J_y^2-n/2-(r-1)(a-1)^2
$$

has $\langle H\rangle\le0$ for this whole class. The score is dimensionless. Subtracting $(a-1)^2$ instead of just the variance also checks the chosen center.

### Proof

The [local decomposition](six-proof.md) reduces to local determinants, each of fixed total number. In upper then lower order write its occupied projector using the convention $C_{ij}=\langle c_j^\dagger c_i\rangle$,

$$
 C=\begin{pmatrix} A&D\\ D^\dagger&B\end{pmatrix}.
$$

Anticommutation gives $J_+J_-=J_x^2+J_y^2+J_z$. Wick contraction gives $\langle J_+J_-\rangle=\mathrm{tr}A-\mathrm{tr}(AB)+|\mathrm{tr}D|^2$, hence $t=|\mathrm{tr}D|^2-\mathrm{tr}(AB)$. Also $\operatorname{Var}a=\mathrm{tr}(A-A^2)=\|D\|_F^2$ by $C^2=C$.

Write $C=VV^\dagger$ with upper and lower blocks $U,L$ of the occupied columns. Polar decomposition gives $U=\sqrt A\,Q$, $L=\sqrt B\,R$ for partial isometries. Thus $D=\sqrt A\,K\sqrt B$ with $K=QR^\dagger$ a contraction. Apply matrix Cauchy–Schwarz twice,

$$
 |\mathrm{tr}D|^2\le \|\sqrt B\sqrt A\|_F^2\|K\|_F^2
 \le r\,\mathrm{tr}(AB),\qquad
 |\mathrm{tr}D|^2\le r\|D\|_F^2.
$$

The first removes at least $1/r$ of the coherent term through exchange. The second bounds what remains by $(r-1)\operatorname{Var}a$. For each component $n$ is fixed. The variance of any $a-cn$ in the mixture is the average of the component variances plus the nonnegative variance of their means. No local site factorization was used.

For occupied columns $\sqrt x\,p_i+\sqrt{1-x}\,h_i$ in orbital notation, $t=r(r-1)x(1-x)$ and $\operatorname{Var}a=rx(1-x)$. These saturate the coefficient for every $0<x<1$ and attain score zero at $x=1/r$. Changing the relative phase merely rotates the two transverse axes. The proof presumes ordinary Slater mixtures. A paired anomalous input, a prepared interacting resource or a selection on the final occupation is a different premise.

## How much local fidelity follows?

Define $|W_r\rangle=J_+|R\rangle/\sqrt r$ with $|R\rangle$ the full lower reference. For **all** states, including correlated ones,

$$
 \langle W_r|\rho|W_r\rangle\ \ge\ \max(0,\langle H\rangle-r+2).
$$

To see this, fix $a=u$, lower count $v$, $n=u+v$ and $m=(u-v)/2$. The largest possible total spin is $j=\min(n,2r-n)/2$. There can be at most that many times two singly occupied pairs. The maximum is attained by symmetrizing the spins of those singles. Since $J_x^2+J_y^2=J^2-J_z^2$, the largest transverse contribution after subtracting $n/2$ is

$$
 \begin{cases}
 uv & n\le r,\\
 (r-u)(r-v)-(n-r) & n>r .
 \end{cases}
$$

Both are at most $u(r-u)$, with a loss of at least one when $n\ne r$ and $u=1$. After the penalty the envelope is $r-1-(u-1)-r(u-1)^2$. For integer $u\ne1$ this is at most $r-2$. At $u=1,n=r$ the unique maximal-spin state at that magnetic quantum number is $W_r$. Lowering $j$ by one lowers the score by $r$. Therefore the top eigenvalue is $r-1$ and the next is $r-2$, attainable with $u=1,n=r-1$. The operator bound $H\le(r-2)I+|W_r\rangle\langle W_r|$ proves the claim. Mixtures of the top two states give equality.

For $r=3$ a two-particle symmetric one-promotion state on two pairs has score one and zero target fidelity. Thus even a violation of the free bound need not imply positive target weight. A local fidelity of one still permits arbitrary excitations in a disjoint register.
