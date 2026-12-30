# A single cosine functional across every cut

[Reader](fringeplane.md) · [Checks](fringeplane-check.md) · [Literature and protocol](fringeplane-protocol.md)

Take at least two stations with independent uniform choices from $K\ge5$ equally spaced angles, or the whole circle. Use the same score $S=E[Y\cos(\sum t_i-\phi)]$ as in [53Z](freshphase-proof.md). Each link has a real **full unit ball** of dimension at least two. Each intermediate choice induces an affine map taking the entire incoming ball into the outgoing ball. The terminal signed expectation is affine and bounded by one in absolute value. Only that carrier passes forward. No rotation or common axes are imposed.

**Result.** $S\le1/2$. At equality there is a linear isometric embedding $W_j$ of a Euclidean plane at every cut $j$. In the corresponding coordinates the state is exactly the sum-angle arrow, each intermediate operation on that disk is the prescribed rotation and the terminal signed mean on it is a projection. Unused directions are undetermined. The quantitative bounds below are averaged over the test inputs. For continuous choices, identities hold almost everywhere unless the maps also depend continuously on settings.

## One cut

Write $z(t)=(\cos t,\sin t)^T$. Write $p$ for the prefix settings and $q$ for the remaining settings. Put $\alpha=\sum p$, $\beta=\phi-\sum q$. Let $u(p)$ be the state at this cut. The remaining operations and reader compose to $a(q)+v(q)^T u$. Since this is valid on the full ball, $|a|+\|v\|\le1$. The desired cosine is $z(\alpha)^Tz(\beta)$. Each direction is centered and has second moment $I/2$. The inputs on either side are independent, so the term with $a$ averages to zero. Set

$$
U=2E[u z(\alpha)^T],\quad V=2E[v z(\beta)^T],\qquad
S=\tfrac14\langle U,V\rangle_F .
$$

Projecting onto the two first harmonics gives $\|U\|_F^2/2\le E\|u\|^2\le1$, likewise for $V$. Hence $S\le1/2$. Equality requires $U=V$, $u=Uz(\alpha)$, $v=Uz(\beta)$ and both vectors unit, forcing $a=0$. The quadratic form $z^T(U^TU-I)z$ vanishes along the tested circle. Its constant and two second harmonic coefficients vanish by discrete orthogonality when $K\ge5$, so $U^TU=I$. The argument works for every cut at once.

At adjacent cuts an intermediate affine map $T_t$ satisfies $T_t(W_j z(s))=W_{j+1}z(s+t)$ on the tested prefixes. Averaging over $s$ kills the affine offset. Taking the first harmonic gives the linear part on both in-plane directions, hence $T_t(W_j x)=W_{j+1}R_t x$ for every $\|x\|\le1$, with $R_t$ the usual planar rotation. This proves the composition statement. Flipping or erasing an unused normal to the plane preserves every score in the ball model. Some such maps would not be quantum channels.

## Stability without a factor for chain length

Set $\Delta=1-2S$, $C=1+2(1+\sqrt2)^2$. At each cut there exists one frame $W$ with

$$
\frac{E\|u-Wz(\alpha)\|^2+E\|v-Wz(\beta)\|^2}{2}\le C\Delta.
$$

To see it, sample the state pair $(u,z(\alpha))$ or the effect pair $(v,z(\beta))$ with equal probability, calling the result $(x,z)$. Write $M=2E[xz^T]=(U+V)/2$, $h=\|M\|_F^2/2=2S+\|U-V\|_F^2/8\le1$. The residual $x-Mz$ is orthogonal to all linear functions of $z$, with squared mean at most $1-h$. Also $E\|Mz\|\ge E[x^TMz]=h$, so $E(1-\|Mz\|)^2\le1-h$.

For $D=M^TM-I$ the circle fourth moment gives

$$
\tfrac14\|D\|_F^2+\tfrac18(\operatorname{tr}D)^2
=E(z^TDz)^2\le(1+\sqrt2)^2(1-h).
$$

The equality follows by expanding the square into harmonics of orders zero, two and four. The inequality uses $\|Mz\|\le\sqrt2$. Take an isometric polar factor $W$, completing missing directions if necessary. Each singular value $\sigma\ge0$ satisfies $|\sigma-1|\le|\sigma^2-1|$. Thus

$$
E\|x-Wz\|^2=E\|x-Mz\|^2+\tfrac12\|M-W\|_F^2\le C(1-h)\le C\Delta.
$$

Every affine ball map is 1-Lipschitz by comparing opposite points. Insert the true state at adjacent cuts and apply the triangle inequality in root mean square to obtain

$$
E_{s,t}\|T_t(W_jz(s))-W_{j+1}z(s+t)\|^2\le 8C\Delta .
$$

Here $s$ is the prefix sum and $t$ the next independently chosen angle. For the output curve, $E a^2\le E(1-\|v\|^2)\le2\Delta$ by the two projection bounds and $2S\le(\|U\|_F^2+\|V\|_F^2)/4$. Expanding the difference of the two inner products and using the cut estimate gives root mean square error of the **conditional mean** at most $(\sqrt2+2\sqrt C)\sqrt\Delta$. These estimates apply afresh at each cut. They require no accumulated estimate from earlier gates. Constants are conservative. With pre-shared random coins independent of settings, condition on the coins. Frames may then depend on them, and the squared estimates hold after averaging.

## Two failures

1. At four ticks with reference zero, the one-link test only uses two orthogonal axes and their negatives. Replace them by unit vectors with mutual inner product 0.8 for both state and effective reader, reversing the suffix sign as in $\beta$. The off-axis target entries have zero weight. The score stays $1/2$ while those entries change by 0.8. This refutes a general four-tick extension.
2. At twelve ticks and $\phi=23\pi/12$, replace the disk by the convex hull of its twelve sampled directions. Discrete rotations remain allowed. Put $x=\sum t_i-\phi$. Then $|\cos x|\le\cos(\pi/12)$ at every vertex. A linear reader giving $\cos x/\cos(\pi/12)$ is legal throughout the polygon and scores $1/(2\cos(\pi/12))$. The reader giving $\cos x+0.1\sin x$ is also legal, since $0.1<\tan(\pi/24)$ and the tightest constraint is at the nearest half-tick. Its score remains $1/2$ by orthogonality. The measurement arrow is too long for the disk. Affine dimension alone does not imply the Euclidean result.
