# From a square in one basis to a finite obstruction in another

[Reader](darkseam.md) · [Checks](darkseam-check.md) · [Literature and protocol](darkseam-protocol.md)

### What path counting gives

Concatenate paths with a primitive nonnegative transfer matrix $K$. Starting weights $\alpha$ and ending weights $\beta$ are nonnegative and nonzero. The cut after $l$ steps and before $m$ further steps has law
$$\Pr(i)=\frac{(\alpha^T K^l)_i(K^m\beta)_i}{\alpha^T K^{l+m}\beta}.$$
If both distances grow, Perron convergence gives $\ell_i r_i/(\ell^T r)$ for positive left and right Perron vectors $\ell,r$. For symmetric $K$ this is $r_i^2/\|r\|^2$. The same product gives the stationary distribution of the [53V transform](lastpulse-proof.md). These facts and the proposed Born interpretation are [prior work](darkseam-protocol.md). With $m=0$, however, the limit is proportional to $\ell_i\beta_i$. A detection at the very end cannot simply be moved to an interior cut.

Also $D^{-1}KD$ with positive diagonal $D$ leaves the interior product invariant, multiplying $\ell_i$ by $D_{ii}$ and dividing $r_i$ by it. Squaring the right vector alone depends on the choice of coordinates or measure. For $K=\left(\begin{smallmatrix}3&2\\2&1\end{smallmatrix}\right)$ and $D=\operatorname{diag}(3,1)$ the first interior probability stays .723607 while the normalized first right square falls to .225342. A calibrated basis and inner product are doing physical work.

### Test one fixed insertion

Take equal real boundary vectors $x=(\cos\theta,\sin\theta)^T$ for $0\le\theta\le\pi/2$. A fixed apparatus that sees just the two boundary indices and sums nonnegative weights internally gives report weights $N=x^TAx$ and $D-N=x^TBx$. Both matrices are entrywise nonnegative, not necessarily symmetric or positive semidefinite, and $D>0$ everywhere. An arbitrary number of internal paths between the same two indices merely changes the entries. The model reports $R=N/D$. A common normalization is allowed on each preparation. Keep the two boundary vectors fixed across the change of analyzer.

A balanced difference output of a coherent wave gives
$$f(\theta)=(\cos\theta-\sin\theta)^2/2=(1-u)/2,\qquad u=\sin 2\theta.$$
The same formula is the probability for an ideal one-excitation state. At equal input any positive term in $A$ forbids a zero. We now quantify the obstruction without requiring an exact zero.

### Theorem

Allow $\max D/\min D\le\kappa$ with $\kappa\ge1$, including infinity. Let
$$k=\min(\kappa,3+2\sqrt2),\qquad
v=\begin{cases}0 & k\le 1+\sqrt2,\\
[k(\sqrt2-1)-1]/(k-1)& k>1+\sqrt2.\end{cases}$$
Put $D_k(u)=1+(k-1)u$. The sharp uniform error is
$$
E=\inf_{A,B}\sup_\theta |R-f|=
\frac{(1-v)D_k(v)}{2[D_k(v)+k]}.
$$
Only the angles with $u=0,v,1$, including their reflections, are needed for the same lower bound. With constant total $E=1/4$. With unrestricted total,
$$\boxed{E=(\sqrt2-1)/4=.10355339059\ldots,\qquad v=1/(2+\sqrt2).}$$

### Proof

For an error limit $e$, the inequalities $(f-e)D\le N\le(f+e)D$ are linear in the two weights. Average them with the exchanged preparation coordinates. This preserves the error limit on any reflection-symmetric test set, preserves nonnegativity and cannot increase the total contrast. Scale the averaged endpoint denominator to one. Then
$$D=1+(h-1)u,\qquad N=a+bu,\quad a,b\ge0,\qquad 1\le h\le\kappa.$$
The balanced input forces $N(1)\le eh$. Thus for every tested $u$,
$$
e\ge\frac{(1-u)D_h(u)}{2[D_h(u)+h]}.\tag{1}
$$
At fixed $u$ this decreases with $h$. For $h\le k$ evaluate at $v$. For a larger $h$ (possible only when $k=3+2\sqrt2$), interpolate the numerator linearly between its two endpoint upper bounds $N(0)\le1/2+e$ and $N(1)\le eh$. Combining with its lower bound at $u$ gives
$$
e\ge\frac{(h-1)u(1-u)}{4D_h(u)}.\tag{2}
$$
This increases with $h$ and at $h=k=3+2\sqrt2,u=v$ equals $E$. This proves the finite lower bound.

Set $D=D_k$ and take the constant numerator $N=kE$. It is realized by $A=kE I$ and $B$ with diagonal $1-kE$ and off-diagonal $k-1$. For $k>1$, the right side of (1) at $h=k$ is $k t(1-t)/[2(k-1)(1+t)]$ with $t=D_k(u)/k\in[1/k,1]$. Its maximum occurs at $t=\max(1/k,\sqrt2-1)$, exactly the stated $v$. For $k=1$ the maximum is at $u=0$. Consequently $N/D\ge f-E$. The error $N/D-f$ is convex in $u$, so its maximum is at an endpoint. At $u=1$ it is $E$ and at zero it is $kE-1/2\le E$ since $(k-1)E\le1/2$ in the stated range. This also implies $kE<1$, establishing feasibility.

### Limits

A signed difference amplitude before squaring replaces $A$ by the projector onto $(1,-1)/\sqrt2$, with negative cross entries and nonnegative report probabilities on all inputs. It gives exact agreement. A path description that recomputes a new positive boundary vector after the analyzer can also agree by supplying $x'=(|x_1-x_2|,|x_1+x_2|)/\sqrt2$ there. The cancellation has then been placed in the boundary transformation. This theorem makes no claim about arbitrary hidden state spaces, many independent copies, preparation labels or general classical fields. It identifies the missing operation in one proposed explanation by positive counting.
