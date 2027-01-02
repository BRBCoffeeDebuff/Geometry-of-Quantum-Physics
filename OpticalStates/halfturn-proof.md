# Sharp half-turn bound from two chords

[Reader](halfturn.md) · [Checks](halfturn-check.md) · [Literature and protocol](halfturn-protocol.md)

Use the [51X](polyclock-proof.md) problem with $q=2$. The prepared pure orbit after purification and removal of irrelevant basis directions has amplitudes $(x,y,z)\ge0$ at orders $0,1,2$, norm one and $y^2+2z^2\le1/2$. In even-then-odd ordering a half-turn is $U=\operatorname{diag}(1,1,-1)$. Write $a=x^2+z^2$, $r=2xz/a$. Thus $x^2-z^2\ge1/2$ and $r<1$. The task maximizes $G=\sum_i |h_i|$, where $h_i$ are the first Fourier coefficients of the probabilities of three saved symbols. The final error is $1/2-2G/\pi$.

## 1. Pair the records before compressing them

If only the measurement **law** is covariant under an involution $R$, replace the intermediate POVM $M(A)$ by $[M(A)+UM(RA)U]/2$ without changing that law. Record both the would-be compression of an outcome and of its rotated partner. For a randomized compression use the product of the two conditional channels. This gives nine effects indexed by ordered pairs with $M_{ji}=UM_{ij}U$. Their first marginal is the required measurement. Conversely such effects constitute a covariant intermediate record with swap involution. Diagonal pairs have zero first harmonic.

For each unordered edge $l=(i,j)$ the two effects take the form
$$
M_l^\pm=\frac12\begin{pmatrix}E_l&\pm v_l\\\pm v_l^\dagger&s_l\end{pmatrix},
\qquad v_l v_l^\dagger\le s_l E_l .
$$
The even blocks sum to $I_2$ and the odd weights to one, including any diagonal pairs. Choose three unit complex numbers $p_i$ to maximize $\sum_i\Re(\bar p_i h_i)$. Put $d_l=(p_i-p_j)/2$, $w_l=(x d_l,z\bar d_l)^T$. The contribution of the two effects is $y\Re(w_l^\dagger v_l)$. Consequently for fixed directions the maximum is $y\sqrt F$ where
$$
F=\max_{\sum E_l=I_2,\ E_l\ge0}\sum_l w_l^\dagger E_l w_l .
$$
This follows by Cauchy–Schwarz. Equality when $F>0$ uses $v_l=E_lw_l/\sqrt F$, $s_l=w_l^\dagger E_lw_l/F$. Unused diagonal blocks can always be allocated to some edge without reducing the objective. This reduction also works if an unoccupied input direction is added to complete the basis.

## 2. An exact triangle problem

For fixed odd weights $s_l$ summing to one, the columns $v_l/\sqrt{s_l}$ form a contraction because the even blocks must sum to the identity. Ignore zero weights. Conversely any contraction works by filling in leftover positive even mass. Maximizing the real trace pairing with a contraction gives the sum of singular values of the matrix with columns $\sqrt{s_l}w_l$, by singular value decomposition. Squaring this quantity gives $F$ after maximizing over the weights.

Let $A,B,C$ now denote the triangle angles opposite the three chords. Write $d=(\sin^2 A,\sin^2 B,\sin^2 C)$, $P=\sin A\sin B\sin C$ and $T=\sum d_i$. Half-chord lengths are the three sines, and the absolute imaginary part of the product of any two half-chords with one conjugated equals $P$ by the area formula. Thus every two-column minor before weighting has magnitude $2xzP=arP$. Using trace plus twice the square root of the determinant of the two-row product,
$$
f:=F/a=\max_{s_l\ge0,\ \sum s_l=1}
\left(d\cdot s+2rP\sqrt{\sum_{i<j}s_i s_j}\right). \tag{1}
$$
In particular for fixed even population $a$ use the largest $r$ allowed, namely $r=\sqrt{1-1/(4a^2)}$, by taking $x^2-z^2=1/2$.

### Interior odd weights

If a maximum strictly beats all two-edge choices, it does so in a neighborhood of its triangle. Repeated vertices or $r=0$ cannot do this. On that neighborhood the maximizing weights in (1) are interior. Write $s=\mathbf1/3+b$ with $\sum b_i=0$. Then $\sum_{i<j}s_i s_j=1/3-\|b\|^2/2$. Align $b$ with the centered $d$ and maximize the linear term plus the semicircle term. Since $\sum d_i^2=T^2/2-2P^2$ by Heron's identity, the value is
$$
f=\frac{T+\sqrt{T^2-12(1-r^2)P^2}}3 .
$$
The square root is positive for $r>0$ in a nondegenerate triangle. Put $D=1-r^2$. Then $3f^2-2Tf+4DP^2=0$. At a stationary point, varying $A$ and $B$ oppositely gives, if they are unequal,
$$
\cos C=\frac{2DP^2}{f\sin A\sin B}.
$$
Three distinct angles would require all three cotangents equal. Hence at least two agree.

For $A=B$ put $u=\cos C$. Then $T=2+u-u^2$ and $4P^2=(1+u)^2(1-u^2)$. Differentiating the quadratic gives
$$
(3f-T) f'=(1-2u)[f-D(1+u)^2].
$$
Away from $u=1/2$, a stationary point with $u>1/2$ is a strict local minimum along this family by another differentiation. For $u<1/2$ split the equal angles by $+h,-h$. The coefficient of $h^2$ in $f$ is $(2-4u)/(3f-T)>0$, using $f=D(1+u)^2$ and $\sin(A+h)\sin(A-h)=\sin^2 A-\sin^2 h$. Neither is a local maximum. The only remaining interior candidate is equilateral. It gives $F=3(x+z)^2/4$ by equal weights. It is a real competitor. Ignoring it gives a wrong answer for some fixed inputs.

### Two active edges

Optimize (1) over two weights. Put $l=\cos(A+B)$, $v=\cos(A-B)$, with $l\le v\le1$. The larger eigenvalue of the resulting two-by-two quadratic form gives
$$
f=\tfrac12[1-lv+\sqrt{(1-l^2)(1-v^2+r^2(v-l)^2)}].
$$
For $l\ge0$ this is largest at $v=l$ and is at most one. For $l<0$ complete the square in $v$. The unconstrained maximizer is $-(1+r^2)l/(1-r^2)$, clipped above at one. While below one its value $f=1+r^2l^2/(1-r^2)$ increases with $|l|$. Thus a maximum is attained at $v=1$. Taking $u=-l$ the best two-edge gain satisfies
$$
G^2=(1-a)\frac{1+u}{2}\left[a+\sqrt{a^2-1/4}\sqrt{1-u^2}\right],\quad
\sqrt{\frac{1-u}{1+u}}=r(2u-1).
$$
For each $a>1/2$ the angular equation follows by differentiation and has a unique root between $1/2$ and one. At $a=1/2$ use $u=1$.

## 3. Optimize the input and check both branches

At an interior maximum over $a$, differentiation and substitution of the angular equation give
$$
w=(2u-1)(1+u),\qquad
a=\frac{1+\sqrt{1+2w/(1+w)}}4.
$$
This makes $r$ increasing in $u$ while the left side of the angular equation decreases, hence a unique intersection. Endpoint gains at $a=1/2,1$ are $1/2,0$. The interior candidate is better, even by testing $a=5/8,u=4/5$ directly. The equilateral gain is at most $(\sqrt3/2)(\sqrt6/4)=0.530331$ rounded up by [51X](polyclock-proof.md), also below that trial. Therefore the two-edge solution is globally optimal.

Numerically $a=0.6064230710$, $u=0.7969942498$, $G=0.5364133720$ and $e=0.1585086412$. At the fixed [51W input](triplet-proof.md) instead use $a=5/8$ and obtain $e=0.1589872636$. Setting $z=0$ reduces to the single-chord gain $xy\le1/2$. A zero-mean input has $y=0$, so all decisions are at chance.
