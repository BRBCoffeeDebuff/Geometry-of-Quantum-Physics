# 71B · One bit that distinguishes two positive scales

[Index](README.md) · [Prior work and test design](onebit-protocol.md) · [Program](onebit.py) · [Data](onebit-data.csv) · [Zero sector](onebit-zero.csv) · [Trials](onebit-trials.csv) · [Replay](README.md#replay)

**One yes-or-no probe can be enough, but it matters which preparations it distinguishes.** A zero-sensitive device might only tell an absent wave from a present one. Instead compare two preparations that give zero weight to the absent wave. They favor large squared gains in different proportions. A difference that persists after spatial averaging has a strong consequence within the polynomial theory. It rules out the ambiguous scale laws of [70X](samepowers.md), even if we know no moments of the meter.

The preparations in the theorem are field-vector states. There is no claim that a distant experimenter can switch the entire vacuum between them. The simulation uses explicitly prepared gain distributions.

![One threshold separates the two ensembles and a truncated algebra gives a misleading projection defect](onebit.png)

## Statement

Keep [70W](onecenter.md) and the same-space product locality of [71A](onemeter.md) for a bounded local effect $0\le B\le1$ and its spatial translates. Drop every meter calibration and integrability condition. Take a real compact unit-variance smear X, central polynomial V and $m_j=\langle\Omega,V^j\Omega\rangle$. If spatial averages of B have different limiting expectations in the two unit vectors
$$
 X\Omega,\qquad V\Omega/\sqrt{m_2},
$$
then all the weighted Hamburger problems of [70Z](sharpcriterion.md) are determinate. In particular the original real field smears are essentially self-adjoint, with strongly local closures. This does not make B a sharp field measurement.

### 1. Reduce to a projection

As in 71A, a weak limit T of averages lies in an abelian invariant algebra whose elements weakly commute with all polynomial fields. For such an element the vacuum on its right or left picks out spatially invariant vectors. In particular for a field word A,
$$
 \langle\Omega,T A\Omega\rangle
 = \langle\Omega,T P A\Omega\rangle,
$$
where P is the spatial projection computed in [70Y](sharpfields.md). All weak limit points have the same vector $T\Omega=PB\Omega$, so all these matrix elements and hence the two rates have unique limits. If the rates differ, some **spectral projection Q** of T separates the same states. The product assumption is what permits the passage from an effect to its spectral projections.

Write $s_j=\langle\Omega,QV^j\Omega\rangle$. The two projection rates are $s_1/m_1$ and $s_2/m_2$ by form commutation and spatial projection. The numbers $s_j$ and $m_j-s_j$ have nonnegative representing measures $\nu_+$ and $\nu_-$ on $[0,\infty)$, without assuming uniqueness. Indeed the polynomial squared form is positive by Q, and its v-weighted version is positive by inserting X on each side and using $PX^2\Omega=V\Omega$. This is the Stieltjes criterion, or use the nonnegative Friedrichs extension on the polynomial completion as in 70W. **Each** measure must charge positive values. Otherwise the two rates would both be zero or both one.

### 2. Particle sectors impose nested projections

Let $H_k$ be the completion of polynomials with squared norm $\int |p|^2 v^k d\mu$ for any representing measure of m. Only the moments matter in this definition. The polynomial-cyclic field space is the orthogonal sum over k of $H_k$ tensored with the ordinary unit-scale k-particle space. To see this, perform the free Wick subtraction with V multiplying each contraction. A k-particle packet with scalar polynomial p has coefficient $v^{k/2}p(v)$ in the comparison representation of 70Y. Their span is dense in the indicated **completions**, without requiring density in the larger full measure spaces.

Inserting Q in an inner product gives the very same contraction rules with $m_j$ replaced by $s_j$. Move the polynomial on the left across Q as a form, then project the combined word on the vacuum by P. Thus Q acts separately in each particle sector, as a projection $Q_k$ on $H_k$ times identity on the packet indices. Its matrix elements on monomials of degrees a and b are $s_{k+a+b}$. In particular
$$
 J_n:H_{k+2n}\longrightarrow H_k,\qquad p\longmapsto v^np
$$
is an isometry with range $L_n=\overline{v^n\mathbb C[v]}$ in $H_k$, and $J_n^\ast Q_k J_n=Q_{k+2n}$. A compression of a projection that is itself a projection has reducing range. Indeed the squared norm missing outside that range is the quadratic form of the compression minus its square. Hence every $L_n$ splits orthogonally into its plus and minus parts under Q.

### 3. There is no room for two positive parts in an indeterminate space

Suppose some k gives an indeterminate Hamburger problem. Its polynomial completion is an [entire-function Hilbert space](onebit-protocol.md), in which every Taylor coefficient at zero is continuous. Thus $\bigcap_n L_n=0$. Also each step $L_n\supset L_{n+1}$ loses at most one dimension, since just one monomial is removed.

The plus and minus parts are precisely closures of the polynomial ideals under the corresponding norms from $v^k d\nu_\pm$, since Q projects a dense set onto a dense set in its range. Both parts of $L_1$ are nonzero, by positive support. Both must suffer a strict drop at some step $n\ge1$, or their intersection over n could not vanish.

After a strict drop in either part it must drop at **every** later step. For at such a step consider the measure $v^{k+2n}d\nu_\pm$. It has no atom at zero. If determinate, polynomials are dense in the multiplication graph norm by the Riesz theorem. Multiples of v are therefore dense in the ordinary norm, since multiplication by v has dense range in the absence of a zero atom. That would preclude the drop. So the weighted measure is indeterminate. All derivatives at zero are now bounded in its polynomial norm. The jth derivative separates $v^j$ from all multiples of $v^{j+1}$ for every j, proving the assertion.

After both parts first drop the total space must lose at least two dimensions per step. This contradicts the one-monomial bound. No k can be indeterminate. This argument uses neither a presumed sector disintegration nor boundedness of V.

## Why two positive weights matter

In the lognormal example evaluation at zero on $H_0$ is bounded. Let Q project onto its representing kernel there and vanish on all excited particle sectors. It annihilates every vector obtained by applying any one field to any polynomial vector, since the resulting vacuum term contains a factor v. The algebra spanned by Q and identity therefore weakly commutes with all field words and is translation invariant. Assign it to each apparatus region. It satisfies the stated product locality while distinguishing vacuum from the one-particle vector. Both positive-weight tests in the theorem give zero. The [kernel calculation](onebit-zero.csv) gives vacuum projection probability about .98135 for log variance four by the same Gram ratio as 70Y. This abstract meter is not a laboratory model. It refutes the simpler proposed witness under the stated hypotheses.

## Checks and limits

[Projection checks](onebit-data.csv) give a defect .225 in a truncated three-dimensional span for a five-value law, falling below $10^{-14}$ in the complete span. The leakage identity holds throughout. Truncation alone would suggest a false obstruction.

In a conditional Gaussian realization, the selected field states weight the far-away scale by $v/m_1$ and $v^2/m_2$. A base law assigning .01 to 10 and .99 to $10/11$ gives large-scale probabilities .10 and .55. For the corresponding **independently synthesized input mixtures** a real threshold $|Q_{\rm read}|\le1$ gives probabilities .6600 and .4541. In 5,000 independent trials per arm reject equal rates for a first-minus-second gap above .10. Bias of .01 each leaves Hoeffding errors below $1.27\times10^{-14}$ and $9.46\times10^{-17}$ under the two registered cases. [Samples](onebit-trials.csv), seed 71002, meet five-error checks. Keep incomplete trials, independently check gain, loss, threshold and tags. Classical Gaussian fields give the same predictions.

**Decision.** One differential bounded response can replace all numerical meter moment assumptions. The preparation of the two vector states and the localization of the whole apparatus algebra remain substantial premises. This is not a signalling protocol, a proof of collapse or evidence for vacuum mixtures.
