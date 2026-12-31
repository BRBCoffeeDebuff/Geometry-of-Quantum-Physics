# 42G · A sharp rank threshold for identical exponential filters

[Reader's guide](fourtimes.md) · [Sources and design](fourtimes-protocol.md) · [Independent tests](fourtimes-check.md)

## Claim

Let $\rho$ be any two-photon density operator on the symmetric square of $L^2(0,\infty)$, one fully addressed channel, and use the [one-pole receiver](polescan-proof.md). Take the exact probability of storing both in that single mode as a function of physical stop time $t$ in an open interval and $\lambda=b+ia$ in an open patch with $a,b>0$. Use the same input state for every setting. Then

* if $\rho$ has rank at most two, no other two-photon state has this image,
* two orthogonal rank-three mixtures can agree for **every** setting, even with all three occupation probabilities,
* independently tunable complex rates in two arms after a balanced splitter suffice for arbitrary pair states, even at one common fixed time.

The first two statements refer to the rank of the **pair density operator**. The Schmidt rank of one pure amplitude is unrestricted. The count law and the number sector are assumed. The proof uses the [standard inertia criterion](fourtimes-protocol.md) and the rank-six quadratic identity cited there. Here is the argument for these particular measurements.

## 1. From a chamber to pairs of endpoint times

Write $\psi$ for the time amplitude of a pure pair, with the unitary transform $e^{-ixt}$ in each variable. Define the oriented integral

$$
 B_\psi(t,u)=\int_u^t \psi(r,t+u-r)\,dr .
$$

It changes sign upon interchanging the endpoints. For $t>u$ the integral adds over a line of constant sum of times in the square with upper corner $(t,t)$. In the coordinates $(s=t+u,t)$ it is $\int_{s-t}^t\psi(r,s-r)\,dr$, well defined on almost every line by Fubini. Hence in distributions
$(\partial_t-\partial_u) B_\psi=2\psi$ by symmetry. No values of the original amplitude on a prescribed line are required. In particular the map is injective.

The two-particle amplitude of the causal storage filter is

$$
 2b\int_{-\infty}^t\!\!\int_{-\infty}^t
 e^{-\lambda(2t-r-v)}\psi(r,v)\,dr\,dv
 =2b\int_{-\infty}^t e^{-\lambda(t-u)} B_\psi(t,u)\,du .
$$

This uses $u=r+v-t$ and the intersection of the line with the past square. The units match because the time amplitude has units of inverse time, $B$ is dimensionless and $b$ is an inverse time. The division by $2b$ is known. All amplitude statements extend to a countable column $\Psi=(\sqrt{p_j}\psi_j)_j$ from the spectral resolution of $\rho$. Probabilities use the squared norm of the column.

## 2. Positive frequencies rule out disconnected pieces

For use at large times let $w(t)=(t-i)^{-2}$ in the chosen time units. Put $U\psi(t,u)=w(t)w(u)B_\psi(t,u)$. The map $U$ is bounded into $L^2(\mathbb R^2)$. Indeed

$$
 |B_\psi(t,u)|^2\le |t-u|\int_{\mathbb R}|\psi(r,t+u-r)|^2 dr .
$$

At fixed $s=t+u$, the integral of $|2t-s||w(t)w(s-t)|^2$ in $t$ is uniformly bounded by splitting $|2t-s|\le |t|+|s-t|$ and using integrability and boundedness of the weights. Injectivity follows from step 1.

**Each time coordinate of $U\psi$ still has nonnegative frequency.** First approximate the input in spectral norm by smooth compactly supported amplitudes inside the positive quadrant. For plane waves the integral is

$$
 (t-u)\int_0^1 e^{-i[(\theta x+(1-\theta)y)t+
 ((1-\theta)x+\theta y)u]}\,d\theta .
$$

Both new frequencies are between the originals. Multiplying by $w(t)w(u)(t-u)$ preserves the half-line support, since $w$ and $t w(t)$ are square integrable with nonnegative spectrum. For instance $(t-i)^{-1}=i\int_0^\infty e^{-x}e^{-ixt}dx$. This proves the assertion for the approximants by integrating in norm. Boundedness of $U$ and closedness of the Fourier subspace give the full claim.

We use this consequence twice. A nonzero $L^2$ function with one-sided Fourier support in each coordinate, either sign allowed separately, is nonzero almost everywhere. In one variable this is [Hardy boundary uniqueness](fourtimes-protocol.md) after the half-plane to disk map, with the usual nonzero Jacobian factor for $H^2$. Equivalently the lower half-plane extension has uniformly bounded horizontal $L^2$ norms by Plancherel. In several variables, almost every section has the required support by partial Plancherel. A zero set of positive measure would give a positive measure of identically zero sections, and iteration in the remaining coordinates gives zero everywhere up to null sets.

## 3. What the data fix

For each of two states indexed by $j=1,2$ write $Z_j(t,u)=(U\Psi_j)(t,u)$ for the weighted column. Its length is the state rank, possibly infinite. For almost every fixed $t$, take the Laplace transform of the **unweighted** column $B_{\Psi_j}(t,t-v)$ in $v>0$. This is a holomorphic vector on $\Re\lambda>0$. Step 2 gives square integrability with a polynomial weight, sufficient for absolute convergence and all derivatives there.

Equal storage probabilities give equal norm squares for the two transforms on the patch. Expand each vector around an interior point. Derivatives in $\lambda,\bar\lambda$ of the norm square give all inner products of the Taylor coefficients. Thus there is an isometry between their closed spans matching the coefficients and hence, by analytic continuation, all transform values. For fixed $t$ one may embed both spans in a common Hilbert space and match them there, extending the embeddings on their orthogonal complements separately. Fourier uniqueness on any vertical line of positive real part gives equal embedded time columns for almost every $u<t$. After multiplication by the weights this identity extends to almost every $u$ by step 2, applied to each coordinate of the difference. The isometry may depend on $t$.

Consequently the difference of Gram entries vanishes whenever the two endpoint pairs have one time in common, for almost every triple of times. It also vanishes on their common diagonal for almost every pair of times. These latter assertions follow from equality of the columns in the common embedding at fixed $t$, including the norms. They do **not** follow from restricting an almost-everywhere equality in four variables to a measure-zero plane. The assertions are measurable scalar identities, so Fubini applies without a measurable choice of the isometries. Antisymmetry permits the common coordinate to be in either position.

## 4. Four times force three directions on each side

If the states differ, $U(\rho_1-\rho_2)U^*$ is nonzero since $U$ is injective and $U^*$ has dense range. It is trace class and has a square-integrable kernel given by the difference of column Gram entries

$$
 D(t,u;s,v)= Z_1(t,u)\cdot\overline{Z_1(s,v)}-
             Z_2(t,u)\cdot\overline{Z_2(s,v)} .
$$

The spectral sums converge in kernel norm. Its Fourier supports have signs $+,+,-,-$ by step 2 and closedness. Hence $D$ is nonzero for almost every quadruple.

Choose four times in the scanned interval, outside all the exceptional null sets in steps 3 and 4 for the finitely many permutations and subsets. For each state form the Gram matrix for the six pairs $12,13,14,23,24,34$. The difference has zero entries for shared endpoints. Each disjoint entry is nonzero. After reordering it is a direct sum of three blocks

$$
 \begin{pmatrix}0&d\\ \bar d&0\end{pmatrix},
 \qquad\text{with eigenvalues }+|d|,-|d|.
$$

The positive index of the difference is bounded by the rank of the first Gram matrix, and the negative index by that of the second, by restriction to the corresponding kernel. Each Gram rank is at most the respective state rank. Thus both states have rank at least three. This is a uniqueness result even against an unrestricted competitor. It gives no lower bound on conditioning.

## 5. Sharpness with ordinary positive-frequency amplitudes

Use time units as above. Let $k=1,2,3,4$ and $h=.4$. In carrier-relative angular frequency take $f_k$ flat of amplitude $1/\sqrt{4h}$ on the two bands $\pm k+[-h,h]$, zero elsewhere. In time these are real envelopes
$f_k(t)=\sqrt{2h/\pi}\cos(kt)\operatorname{sinc}(ht/\pi)$ with normalized sinc. Multiply each by $e^{-10it}$ for the physical positive-frequency wave. The four envelopes and their derivatives normalized by $s_k=\sqrt{k^2+h^2/3}$ form an orthonormal system by disjoint supports and parity.

For $i<j$ use the antisymmetric functions
$B_{ij}(t,u)=e^{-10i(t+u)}[f_i(t)f_j(u)-f_j(t)f_i(u)]$.
Their symmetric inverse images are
$\psi_{ij}=(\partial_t-\partial_u)B_{ij}/2$ by the fundamental theorem of calculus at fixed $t+u$ and the zero diagonal. The common carrier cancels from the derivative difference. Their norms are $n_{ij}=\sqrt{(s_i^2+s_j^2)/2}$ from the four orthogonal product terms. Let $e_{ij}=\psi_{ij}/n_{ij}$. The six $e$ are orthonormal.

Pair $P=12,13,14$ respectively with its complement $Q=34,24,23$, using signs $\sigma_P=+1,-1,+1$. The two sources draw the three pure amplitudes

$$
 (e_P\pm \sigma_P e_Q)/\sqrt2,\qquad
 w_P=\frac{n_P n_Q}{\sum_R n_R n_{\bar R}},
$$

where the denominator sums over the three listed first pairs and $\bar R$ denotes the complement. Weights are positive and the two supports are orthogonal. Each cross term between complements has zero one-body partial trace because the bands are disjoint. The one-body images therefore agree.

The difference of the unweighted endpoint kernels at $(t,u;t,v)$ is proportional to
$\sum_P \sigma_P[B_P(t,u)\overline{B_Q(t,v)}+B_Q(t,u)\overline{B_P(t,v)}]$.
After removing a common phase this is the determinant of four real rows $f(t),f(u),f(t),f(v)$ expanded by two-row minors, where $f(t)=(f_1(t),\ldots,f_4(t))$. The repeated row makes it zero. This is the polarized Plücker identity. Integrating as in step 1 gives identical double images for all settings. With known occupation at most two, the mean and double probability determine all three occupation probabilities. Thus neither the one-body scan nor the other occupations remove this ambiguity.

## 6. What restores the missing comparison?

Split the input with vacuum, stop both arms at one fixed time, and vary their complex rates **independently** over open patches. Given an incident pair the probability of one in each register is half the expectation of the product of the two one-body row effects. The factor one half is the splitter chance. For a zero difference in these data, fix one row and apply [41W polarization and totality](polescan-proof.md#why-any-open-patch-suffices-in-exact-arithmetic) in the other. Every matrix element in that coordinate vanishes. Now polarize in the remaining coordinate, using the same argument for complex matrix elements by linearity. Products of dense spans are total. The difference operator extended by zero on the antisymmetric subspace is zero.

The two arms implement different single-particle rows. Their amplitude is not the product of two independent Laplace transforms of the **same endpoint integral** from step 1. Matching both settings restores the single-chamber ambiguity. An arbitrary measurement on the joint pair, an extra unknown polarization, a finite set of settings, loss of the labels or a superposition of photon numbers requires its own analysis. Neither the positive-frequency assumption nor the existence of photon occupation was derived here.
