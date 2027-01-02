# A bounded relative witness without a surface budget

[Reader](pairprobe.md) · [Checks](pairprobe-check.md) · [Literature and protocol](pairprobe-protocol.md)

Use the unitary representation, common purified source and fixed reader of [53A](softmark-proof.md) with $m\ge3$. Drop all moment assumptions. Let $\delta$ be the source weight outside the fundamental and conjugate types of $SU(m)$. Let $D,\kappa$ be as in 53A. For a uniform permutation with a chosen determinant-one representative, follow it by independent uniform powers of the central scalar $e^{-2\pi i/m}I$ and one of the [53B masks](phaseguard-proof.md). Write $e$ for mean label failure including misses. All relative commands are lifted within $SU(m)$.

For the interference test use Haar orientation, except at $m=3$ where we use Haar with probability $36/41$ and the Fourier mixer after a uniform 53B mask with probability $5/41$. Correct the Fourier determinant by a scalar. Independently choose a uniform unordered pair and opposite turns $\pm\theta$ with density $(1+\cos\theta)/(2\pi)$ on one cycle. Interfere the turned branch with the identically oriented bypass, using an ideal balanced control. Then
$$W=2m\Pr(\mathrm{dark})\ \ge\ 1+\kappa\delta-2D\sqrt{\delta e/m}-De.$$
In particular 53A's bound $d$ on $\delta$ holds with $\epsilon=\max(0,W-1)$. The scaling is dimensionless.

### What the dark port measures

On a joint torus weight $q$, the difference $k=q_i-q_j$ is integral by [relative closure](emptyarm-proof.md). The conditional dark rate is $|1-e^{ik\theta}|^2/4$. The Fourier coefficients of the density are 1 at zero, $1/2$ at $\pm1$ and zero elsewhere. Thus four times the angle-averaged probability is $\min(|k|,2)$. The score on the oriented state averages the following diagonal observable,
$$F(q)=\frac1{m-1}\sum_{i<j}\min(|q_i-q_j|,2).$$
In particular absolute common shifts cancel. For range at least two, choose extreme entries. Their edge contributes two and each other entry contributes at least two on its two incident edges to the extremes by the clipped triangle inequality. Thus $F\ge2$. At range one, with $r$ high entries, $F=r(m-r)/(m-1)$. This equals one only for $r=1,m-1$. Range zero costs zero. The bound $0\le F\le m$ permits summing over all types without a cutoff.

### What the label check contributes

Retain the notation $x,p$ for center-trivial and invariant weights from 53A. Let $b$ be the weight on off-diagonal matrix units in adjoint copies, so $b\le x-p$. At each requested label average the calibrated **vectors** conditioned on that label. The center average projects onto the center-trivial space. The diagonal mask average annihilates the adjoint off-diagonal units since its residues are distinct. Permutations preserve their span. The resulting $m$ vectors each have squared norm at most $x-b$ and the same invariant component. Some higher weights can survive this finite average.

Apply the reader isometry of 53A to these vectors. The correct pieces for distinct labels are orthogonal. The average of the wrong pieces has norm at most $\sqrt e$ by convexity and the uniform label distribution. Projecting the original mean onto the invariant subspace gives
$$\sqrt p\le\sqrt{(x-b)/m}+\sqrt e,\qquad
p\le (x-b)/m+2\sqrt{xe/m}+e.$$
Only the probabilities of the actual preparations enter $e$.

### Irreducible contributions

The two desired types have $F=1$. On unwanted types with either defining center character the only possible range-one weights have the corresponding single exceptional entry. By the [raising map in 53A](softmark-proof.md), they occupy at most $2/(m+1)$ of that type. Every other weight there has range at least two. Haar therefore gives excess at least $(m-1)/(m+1)$, or at least $18/41$ after the mixture for three paths. On other nontrivial center characters ($m\ge4$), every weight has excess at least $(m-3)/(m-1)\ge\kappa$ using $2\le r\le m-2$ in the range-one case. In all, the contribution on $\delta-x$ is at least $(1+\kappa)(\delta-x)$.

On center-trivial types every nonzero relative weight has range at least two. The [zero-weight dimension bound](pathmark-proof.md) gives at least $D(x-p)$ for $m\ge4$. For three paths, outside scalars and adjoints the Haar part alone gives $D=64/41$ per unit weight by [53A, Step 3](softmark-proof.md). For adjoints the Haar score is $3/2$. The three-path mask residues $1,2,4$ modulo seven have six distinct nonzero ordered differences, hence eliminate all root cross terms and root–diagonal terms. Fourier moves the traceless diagonal entirely off diagonal, while each matrix unit off the diagonal has off-diagonal output fraction $2/3$. Their respective Fourier scores are $2,4/3$. Thus the combined neutral lower bound is $D(x-p)-(10/123)b$. The gain $Db/3$ from the invariant bound covers the loss.

Adding the contributions proves the inequality since $x\le\delta$ and $D(1-1/m)-1\ge\kappa$. To also infer the [53B averaged output law](phaseguard-proof.md) one needs its calibration error bound per requested permutation at the relevant common lift, averaged over the masks. The single mean error here only certifies representation weight.
