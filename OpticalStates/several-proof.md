# 41E · Why finite collective acceptance still fails

[Reader](several.md) · [Prior work](several-protocol.md) · [Near-certain family and tests](several-check.md)

## Statement

Use the filled reference and smooth pointwise unitary of [41D](resolved-proof.md), with finitely many channels and a finite orthonormal family of smooth diagonal density annihilators $b_i$. Orthonormality means
$$
 [b_i,b_j^\dagger]=\sum_{a,n\ge1}n f_{ia,-n}\overline{f_{ja,-n}}=\delta_{ij}.
$$
The same allowance for the open-line chart and constants as in 41D applies. Count $N=\sum_i b_i^\dagger b_i$. The output cannot have $N=1$ with certainty. This statement includes arbitrary orthonormal changes of basis within the accepted space and arbitrary unobserved excitations. It does not assert a bound uniform in the number of modes.

The example in [the calculation](several-check.md) gives $P(N=1)=1-1/m$ with $m-1$ accepted modes. Thus the supremum over finite systems is one. This is compatible with the earlier [minimum-cost ceiling](wavecount-proof.md) because the example spends increasing harmonic cost.

## 1. One end of the transition has to be shared

Suppose $N\Psi=\Psi$. Then $b_i b_j\Psi=0$ for all $i,j$ and the means of $b_i$ vanish. Rotate the accepted modes to diagonalize the Gram matrix of $b_i\Psi$. Discard its zero directions, which annihilate $\Psi$ and contribute zero to $N\Psi$. Let $r$ positive eigenvalues $\lambda_i$ remain, $\sum\lambda_i=1$. If $r=1$, 41D already excludes this state. Take $r\ge2$.

Use the one-body blocks $A_i,D_i,C_i,B_i$ of $F_i=U^\dagger\operatorname{diag}(f_{ia})U$ as in 41D. Every linear combination of $C_i$ has rank at most one by the two-pair minors for the square of the corresponding annihilator. The matrices are Hilbert–Schmidt orthogonal, with squared norms $\lambda_i$. Either all have one common bra or all have one common ket. Indeed, two rank-one terms independent at both ends would sum to rank two. If two share just the bra, every further term must also share it to avoid rank two with one of them. The other case is symmetric.

We can assume a shared bra. For a shared ket transpose each matrix symbol and reverse the level labels $j\mapsto-1-j$ in the transpose of the one-body operator. This gives the multiplier $F_i^{\mathsf T}$, exchanging $A_i,B_i$ under transpose and transposing $C_i$. It preserves the scalar functions with diagonalizer $\bar U$. The necessary one-pair equations below are transposed with a common minus sign. No physical charge-conjugation symmetry need be postulated.

The rank-one Hankel forms have the **same** shift ratio, since their block column sequences as functions of the input index are proportional. Perform the common change of clock in 41D. Then
$$
 C_i=\sqrt{\lambda_i}|u_i\rangle\langle z^{-1}v|,\qquad
 F_{i,1}=\sqrt{\lambda_i}u_i v^\dagger,\qquad F_{i,n}=0\quad(n>1).
$$
Here $u_i$ are orthonormal constant channel vectors by the Gram condition, $v$ is a unit vector and $v^\dagger u_i=0$ by tracing $F_{i,1}$. In particular $r+1$ cannot exceed the number of channels.

## 2. From a sum of one-pair equations to a sphere

Write $y=z^{-1}v$. The one-pair equations are
$$
 B_i C_j-C_j A_i=0\quad(\text{all } i,j),\qquad
 \sum_i(B_i^\dagger C_i-C_i A_i^\dagger)=0 .
$$
The first gives $B_i u_j=\alpha_i u_j$ and $A_i^\dagger y=\bar\alpha_i y$. In the second, testing on the occupied complement of $y$ and using independence of the $u_i$ gives $A_i y=\alpha_i y$. Testing on $y$ gives
$\sum_i\sqrt{\lambda_i}(B_i^\dagger-\bar\alpha_i I)u_i=0$. It would be unjustified to impose this last equation term by term.

Set $G_i=F_i-\alpha_i I$ and $g_a=(f_{ia}-\alpha_i)_{i=1}^r$. Including the crossing blocks yields
$$
 G_i v=z\sqrt{\lambda_i}u_i,\qquad
 \sum_i\sqrt{\lambda_i}G_i^\dagger u_i=z^{-1}v,\qquad
 \sum_iG_i^\dagger G_i v=v.
$$
In the last step $C_i^\dagger u_i=\sqrt{\lambda_i}y$ supplied the occupied components in the second equation. The vector function $g_a$ has norm one wherever the $a$ component of $Uv$ is nonzero.

Group identical tuples $g_a$ into classes, active when their total projected weight is nonzero somewhere. Each active class has $\|g_a\|=1$ on the entire circle. To see this, choose a scalar linear combination separating the distinct tuples as functions, avoiding finitely many proper hyperplanes. Apply the product and boundary uniqueness argument of 41D §2 to that combination of $G_i$. The class weight is positive on a dense open set. Multiplicities in each active class still count separately in the Dirichlet sum.

## 3. Counting how many functions must vanish at the center

Vector functions of unit boundary norm need not have integer Dirichlet cost. We instead prove that at least $r+1$ active channel tuples vanish at the same interior point.

Use $w=1/z$ as disk coordinate. Put $E=I-vv^\dagger+wvv^\dagger$ and on the boundary form $H_i=E^\dagger G_i E$. These matrices extend analytically to $w=0$.

* The only pole of $G_i$ in $w$ is the first-order term from $v$ to $u_i$. Right multiplication removes it. The row $v^\dagger G_{i,0}$ vanishes by $A_i^\dagger y=\bar\alpha_i y$, so left multiplication creates no pole.
* $H_i(w)v=\sqrt{\lambda_i}u_i$ everywhere. The constant term of $G_i$ kills every $u_j$ by the equation for $B_i$. Hence $H_i(0)u_j$ can only be a multiple $c_{ij}v$, from the first power of $w$ in that row.
* The $H_i$ commute on the boundary, hence throughout the disk by analytic uniqueness. On $u_k$ at zero this implies $c_{jk}\sqrt{\lambda_i}u_i=c_{ik}\sqrt{\lambda_j}u_j$. For any $j$ choose $i\ne j$. Independence gives $c_{jk}=0$.

Consequently $R=\operatorname{span}(v,u_1,\ldots,u_r)$ is invariant under each $H_i(0)$ and all products of length two vanish on $R$ there. For any scalar combination $H=\sum t_i H_i$ write $\eta_a=\sum t_i g_{ia}$. Choose $t$ so $\eta_a(0)\ne0$ whenever $g_a(0)\ne0$. Consider the analytic map on the fixed subspace $R$
$$
 K(w)=\left.\prod_{a:\,g_a(0)\ne0}(H(w)-\eta_a(w) I)\right|_R .
$$
At zero every factor restricts to an invertible operator on $R$, a nonzero scalar shift of a nilpotent. Thus $K(0)$ has rank $r+1$.

On the circle the common diagonalizing matrix is $UE$. The coordinates of $R$ there are supported on the active classes, since $E v=w v$ and $u_i=H_i v/\sqrt{\lambda_i}$. Every channel with $g_a(0)\ne0$ is killed by the product. Hence the boundary rank is at most the number of active channels with $g_a(0)=0$. If this number were smaller than $r+1$, every maximal minor of $K$ would vanish on the boundary and thus at zero, a contradiction. This argument needs no continuation of individual eigenvectors through degeneracies.

## 4. The deficit of one

For an active vanishing tuple write $g_a=\sum_{n\ge1}g_{a,n} w^n$. Parseval and the unit boundary norm give
$$
 \sum_{n\ge1} n\|g_{a,n}\|^2\ \ge\ \sum_{n\ge1}\|g_{a,n}\|^2=1.
$$
But the total over **all** channels is precisely $r$, by the normalization of the remaining modes, invariance of the disk Dirichlet integral under clock changes, and irrelevance of constant shifts. We have required at least $r+1$. This contradiction proves the claim.

The argument uses the zero-multiple condition and also the full one-pair equation for an eigenstate of total number. A mixture with blanks lacks that equation. Excluding perfect operation alone gives no finite-precision rejection threshold for the entire class. No conclusion about a nonlinear detector, a conditioning protocol or arbitrary nonsmooth infinite mode acceptance has been drawn.
