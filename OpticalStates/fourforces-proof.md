# The exact visibility for a common cosine record

[Reader](fourforces.md) · [Checks](fourforces-check.md) · [Protocol and literature](fourforces-protocol.md)

## Theorem and domain

A classical direction $u$ is drawn with density $4(x\cdot u)_+$ relative to uniform probability on $S^2$, where $x$ is any **pure** qubit input. The later choice of analyzer is independent of the record given the input. A reader gets the direction, knows the whole requested analyzer, may use private randomness and has no additional input information. There is no restriction tying the response for one effect across different measurement contexts.

For **every finite qubit POVM** $E_i=a_i I+b_i\cdot\sigma$, the rates $a_i+v x\cdot b_i$ can be reproduced for every pure $x$ by such a reader if $0\le v\le\sqrt3/2$. This constant is best possible. Visibility refers to depolarization of the analyzer, preserving each weight $a_i$. No classical description of state update, shared entanglement, or the scale of action is inferred.

The central geometric claim is independently stated as follows. For finitely many sites $z_i\in\mathbb R^3$ and weights $a_i\ge0$ summing to one, put

$$
Q(a)=\min_q\sum_i a_i\|z_i-q\|,\qquad
C(a)=2E_u\min_t\sum_i a_i|z_i\cdot u-t|.
$$

Then $C(a)\ge\alpha Q(a)$ for $\alpha=\sqrt3/2$, with equality for three equally weighted vertices of an equilateral triangle. The [support-function proof](shadowmedian-proof.md) identifies these two costs with the maxima of $\sum_i z_i\cdot b_i$ over conventional and cosine-readable analyzers at fixed weights. Thus the inequality gives existence of a response for each analyzer by convex separation. For the sufficient direction it is enough to use odd functions $g_i$ with $\sum g_i=0$, $|g_i|\le a_i$, and return label $i$ with probability $a_i+g_i(u)$. The converse for a universal visibility follows from the [finite trine obstruction](sixtrine-proof.md) without any assumption about the functional form of a reader.

## 1. Vary just the weights

Use the [four-site reduction and planar bound](shadowmedian-proof.md). To recall the reduction, fix a minimizing center and balancing unit directions from it to the sites, with a vector of norm at most one at a coincident site. Decompose the weights into extreme nonnegative solutions with total one and the same zero vector sum. At most four weights survive in each term. The spatial cost is linear on these weights because the center stays optimal. The projected cost is concave in the weights. Three sites or any coplanar configuration already satisfy the claim.

Suppose **one fixed noncoplanar quadruple** violates it. No optimization over site locations is necessary. Minimize $C/Q$ over its weights with $a_i\le1/2$. This is compact and $Q$ is strictly positive there, since the sites are distinct and no one weight can be one. A site with weight at least half is a common median in every projection, giving $C=Q$. A zero weight leaves at most three sites. Thus a violating minimum $v<\alpha$ would have every $0<a_i<1/2$.

The geometric median $q$ is unique by strict convexity for noncollinear positively weighted sites. Write $r_i=\|z_i-q\|$. The derivative of $Q$ in a weight direction $h$ of sum zero is $\sum h_i r_i$. Indeed the minimizing centers remain in the compact convex hull of the sites and converge to $q$ by uniqueness. Evaluating each cost at the other minimizer sandwiches its difference quotient. This also works when the median is a site.

For **any** probability vector $p$ on these four sites, consider $a'=a+\epsilon(a-p)$. This is feasible for small enough positive $\epsilon$ because the minimizing weights are interior. Since $a=(a'+\epsilon p)/(1+\epsilon)$, concavity gives

$$
vQ(a')\le C(a')\le (1+\epsilon)C(a)-\epsilon C(p).
$$

Subtract $C(a)=vQ(a)$ and pass to the one-sided derivative. We have obtained

$$
\boxed{C(p)\le v\sum_i p_i r_i\quad\text{for every }p.}
$$

The extrapolation away from $p$ matters for the sign of this bound.

Apply it to weights one half at each end of any pair. Both costs for that pair are half its distance. Thus $\|z_i-z_j\|\le v(r_i+r_j)$. This excludes $r_i=0$, since $v<1$. Define unit directions $x_i=(z_i-q)/r_i$. They span three dimensions and $\sum a_i x_i=0$ by the spatial median condition. Squaring the pair bound gives

$$
x_i\cdot x_j\ge 1-2v^2+\frac{(1-v^2)(r_i-r_j)^2}{2r_i r_j}>-1/2 .
$$

We now contradict the boxed bound for **uniform** weights.

## 2. A four-direction lemma

Let four unit vectors span three dimensions, have a strictly positive balancing combination, and satisfy $x_i\cdot x_j>-1/2$ for every pair. For uniform $u$ put $s_i(u)=+1$ for the two largest $x_i\cdot u$ and $-1$ for the remaining two. Ties have measure zero. We claim

$$
G_i=2E[u s_i(u)]\quad\Longrightarrow\quad x_i\cdot G_i>\sqrt3/2\qquad\text{for every }i.
$$

**Draw the other three directions from the chosen pole.** With $x_i$ the north pole write $x_j=(y_j,c_j)$ in horizontal and vertical coordinates. In the horizontal plane draw

$$
w_j=\frac{y_j}{1-c_j},\qquad R=1/\sqrt3.
$$

The three $w_j$ form a triangle containing zero strictly inside. Indeed their positive weights $a_j(1-c_j)$ balance horizontally and the projections span the plane. Each vertex lies outside the radius $R$ disk since $\|w_j\|^2=(1+c_j)/(1-c_j)>1/3$.

**Every side of the triangle enters the open disk.** For the side joining $w_j,w_k$ let $l$ be the remaining index other than $i,j,k$. The normalized convex combination of the three original directions except $x_l$ is $-b x_l$ with $b=a_l/(1-a_l)$. Its dot product with $x_l$ shows $b<1/2$ since all three other dot products exceed $-1/2$. Project this combination by the same map. The pole contributes zero to numerator and denominator, so the image

$$
w_*=\frac{-b\,y_l}{1+b c_l}
$$

is a convex combination of $w_j,w_k$. Its squared length is at most $b^2/(1-b^2)<1/3$, by $(1+b c_l)^2-(1-c_l^2)(1-b^2)=(c_l+b)^2$. Thus the perpendicular foot from zero to each side lies strictly inside the segment and its distance $h$ satisfies $0<h<R$.

**Integrate the sign at the pole.** A uniform sphere point is $u=(\sqrt{1-t^2}\,n,t)$, with $t$ uniform on $[-1,1]$ and $n$ an independent uniform circle direction. The chosen pole wins against $j$ exactly when $t/\sqrt{1-t^2}> w_j\cdot n$. It ranks in the top two if it wins against at least two of the three. With $m(n)$ the median of the three projected numbers, the vertical threshold is $t_*=m/\sqrt{1+m^2}$. Integration gives

$$
x_i\cdot G_i= E_n[1-t_*^2]=E_n\frac{1}{1+m(n)^2}.
$$

**Bound the median in every angular sector.** For almost every $n$ two projections have one sign and the third the other, by positive balance. Where $w_j,w_k$ both project positively, $m$ is the smaller of those two positive projections. This sector runs from one zero projection to the other. Their common value occurs once, when $n$ points toward the perpendicular foot on their side. There it is $h$. On each half of this sector, starting at the zero endpoint, the smaller projection has the form

$$
h\,\frac{\sin\theta}{\sin A},\qquad 0\le\theta\le A<\pi/2.
$$

Indeed each endpoint vector makes an acute angle with the foot direction and the two straddle that direction, since the foot is interior. Each sine therefore rises from zero to the common height on its own half. Negative sectors are obtained by reversing $n$. These pieces cover the circle up to endpoints.

For $0\le t\le1$, $\sin(tA)/\sin A\le\sin(t\pi/2)$ because the ratio increases with $A$ up to $\pi/2$ by monotonicity of $s\cot s$. On **each** piece, after rescaling to unit length, the average of $1/(1+m^2)$ is strictly greater than

$$
\int_0^1\frac{dt}{1+R^2\sin^2(t\pi/2)}
=\frac{1}{\sqrt{1+R^2}}=\frac{\sqrt3}{2}.
$$

The integral follows by substituting the tangent. The pieces may have different widths. Averaging by their actual widths proves the lemma.

## 3. Close the contradiction

For uniform weights $p_i=1/4$, any four signs with sum zero give a lower bound on the sum of absolute deviations in each projection. Use the signs ranked by the **unit directions** above, even if the actual sites have different radii. For every $t$,

$$
\sum_i |z_i\cdot u-t|\ge\sum_i s_i(u)(z_i\cdot u-t)
=\sum_i r_i s_i(u)x_i\cdot u.
$$

Hence $C(p)\ge\frac14\sum_i r_i\, x_i\cdot G_i>\frac\alpha4\sum_i r_i$, contradicting the boxed inequality at $v<\alpha$. No noncoplanar counterexample exists. Degenerate configurations were covered at the start. In particular, the proof needs no compactness assertion over shapes, no differentiability of the projected median, and no numerical lower bound.

The result is conditional on exactly the stated record and readout. The universal part is an existence proof. It does not give a simple optimal reader for every analyzer, a physical source of the direction, or a detector dynamics.
