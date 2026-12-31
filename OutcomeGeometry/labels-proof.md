# 35X · From Gaussian similarities to a countable optical law

[Explanation](labels.md) · [Prior work and frozen comparison](labels-protocol.md) · [Tests and failure cases](labels-check.md)

## 1. Inputs, and two separate versions of the result

At a finite number $d$ of calibrated modes use complex wave amplitudes $z$. Choose the normalization so $\|z\|^2$ is the [minimum wave action](../ActionScale/boundary.md) divided by a positive reference action $a$. A common measurement family assigns probabilities of passing matched tests. Give it the calibrated wave rule

$$
 P(z,w)=\exp(-\|z-w\|^2). \tag{1}
$$

This is an assumption about the source and receiver. The minimization alone does not imply it. Earlier [33R](../ActionScale/divide-proof.md) and [34](../RayGeometry/route.md) discuss other premises leading to that form. We only use similarities, with no assumed photon-number operators, ladder, Fock vectors, field commutators or coherent-state expansion.

For one choice of orthonormal **wave** coordinates give the incident wave powers $\lambda_i=|z_i|^2$, dimensionless actions in these units. Randomize every mode phase independently and uniformly. Let $p_\lambda(j)$ be the resulting record probabilities on an initially unnumbered finite or countable set. Use the same set for all powers. Outcomes are nonnegative and normalized. The probability of matching records on independent launches at powers $\lambda,\mu$ is their dot product. The mean pass probability of the corresponding independent wave preparation and matched test, computed directly from (1), is

$$
 K(\lambda,\mu)=e^{-|\lambda|-|\mu|}\prod_i I_0(2\sqrt{\lambda_i\mu_i})
 =\sum_{\alpha\in\mathbb N_0^d}\pi_\alpha(\lambda)\pi_\alpha(\mu),
 \quad
 \pi_\alpha(\lambda)=e^{-|\lambda|}\frac{\lambda^\alpha}{\alpha!}. \tag{2}
$$

Here $|\lambda|=\sum_i\lambda_i$, $\alpha!=\prod_i\alpha_i!$ and $\lambda^\alpha=\prod_i\lambda_i^{\alpha_i}$ with $0^0=1$. To check the series, expand the two exponentials of $\sqrt{\lambda_i\mu_i}\,e^{\pm i\theta}$ under the phase integral. Only matched powers survive. All sums converge absolutely at finite powers. The Bessel formula and its conventional interpretation are [established](labels-protocol.md#prior-results-and-remaining-question). For now $\pi$ is just one factorization of a measured similarity.

Fix positive weights $b_i$ with no nonzero integer relation. Calibrate along **one path** $\lambda_i(t)=t^{b_i}$ on any sequence $0<t_k<1$ tending to zero. In one mode take $b_1=1$, in two take $(1,\sqrt2)$. No simultaneous equality on the full positive cone is needed.

**Version A, a comparison of pairs.** Suppose for every pair on the sequence that
$$
 \sum_j p_\lambda(j)p_\mu(j)=K(\lambda,\mu).
$$
Then, up to the same relabeling at every calibration point, $p_\lambda$ has exactly the independent Poisson weights $\pi_\alpha(\lambda)$. Extra labels have zero probability there. No finite set suffices as an alphabet. This version makes no shared geometry assumption for records. It does not predict unrelated preparations or sharp-to-sharp transitions.

**Version B, one scalar comparison per power and a shared geometry.** As in [35W](gram-proof.md) suppose the wave and record labels have reciprocal matched probabilities forming a positive semidefinite matrix on any finite list. This is a real probability Gram condition. The centered criterion suffices when full finite normalized bases are available as in 35W. For infinitely many labels we impose full positivity explicitly. Require that distinct record labels $R_j$ in a basis are perfectly distinguishable and self-matched, $P(R_i,R_j)=\delta_{ij}$, and $P(z,R_j)$ are actual record probabilities. This assumes the existence of corresponding sharp preparations and a normalized measurement. Require only

$$
 \sum_j p_\lambda(j)^2\ \ge\ K(\lambda,\lambda) \tag{3}
$$

on the sequence. The opposite inequality follows from geometry. Thus (3) asks for exact saturation. Then the same label identification holds and extends to every wave satisfying (1) in the same geometry, even without phase averaging. With this calibration in each of two wave bases, the shared map also forces **every transition probability between their active sharp records**. In a single frequency with independently fixed mean energies it forces equal energy steps. The proofs distinguish these conclusions below.

## 2. Why even unlabeled records have to fall into place

For brevity write $\pi(t)$ for the vector of coefficients in (2) along the path. Order the indices by $r_\alpha=b\cdot\alpha$. All are different and only finitely many lie below any given bound.

**Density.** The vectors $\pi(t_k)$ span a dense subspace of $\ell^2(\mathbb N_0^d)$. If a nonzero vector were orthogonal to them, take its first nonzero coefficient in this order. Multiply the scalar products by $e^{|\lambda|}$ and divide by the corresponding $t^{r_\alpha}$. Along the sequence every later term vanishes in the limit, leaving the first coefficient divided by $\alpha!$. This contradicts orthogonality. The limit is justified by absolute summability at any fixed larger $t<1$ and domination after rescaling. The same first-term argument applies to any absolutely convergent series with these exponents.

**An isometry without a physical state postulate.** In version A equality of all pairwise inner products defines an isometry $Q$ from this dense span into the record space $\ell^2(j)$, sending $\pi(t_k)$ to $p_{\lambda(t_k)}$. Linear relations are preserved because their squared norms agree. Extend by continuity. Write $u_\alpha=Qe_\alpha$ for its orthonormal columns. On the calibration sequence,

$$
 e^{|\lambda|}p_\lambda=\sum_\alpha u_\alpha t^{r_\alpha}/\alpha!. \tag{4}
$$

**Peel off the first remaining label.** For each earlier column already identified as a coordinate vector, orthogonality kills every other contribution at its coordinate. That record therefore has exactly its stated Poisson weight. Remove those coordinates. The remaining vector is nonnegative and its total mass is the sum of the remaining Poisson weights by normalization. Multiply by $e^{|\lambda|}\alpha!/t^{r_\alpha}$ for the next index. In $\ell^2$ this converges to $u_\alpha$ by the first-term argument. Its sum of entries tends to one by the scalar exponential series. Fatou's inequality gives $u_\alpha\ge0$ and $\|u_\alpha\|_1\le1$. But $\|u_\alpha\|_2=1$. A nonnegative vector of Euclidean norm one and total at most one is concentrated at one coordinate of size one. This also starts the induction at the vacuum. Orthogonality keeps the coordinates distinct. This proves version A, including an infinite alphabet, without interchanging the infinite label sum with a nonuniform limit.

The argument even permits subnormalized recorded probabilities of total at most one with the missing mass kept separate in the calibration comparison. At each step the upper mass bound suffices. The result forces normalization on the calibrated sequence. A blanket inference about actual missed events is unwarranted if one first removes them from the denominators.

## 3. What the shared map adds

For version B factor the positive kernel as inner products of unit vectors $F(z)$ and $R_j$ in a real Hilbert space. This mathematical representation follows by completing finite linear combinations modulo zero norm. The wave map is norm continuous by (1), so its phase averages $A(\lambda)$ exist. Then
$$
 \langle A(\lambda),A(\mu)\rangle=K(\lambda,\mu),\qquad
 \langle A(\lambda),R_j\rangle=p_\lambda(j).
$$
Bessel's inequality proves the upper bound on (3). Equality says $A(\lambda)$ lies entirely in the closed span of the orthonormal $R_j$. This gives version A on the sequence. It also identifies the vectors themselves. The feature-map isometry taking $\pi(\lambda)$ to $A(\lambda)$ sends $e_\alpha$ to the matched record vector $R_\alpha$ under the recovered relabeling. By density and (2), at any other calibrated powers,
$$
 A(\lambda)=\sum_\alpha \pi_\alpha(\lambda)R_\alpha .
$$
Indeed inner products with the dense calibration family agree and the candidate has the full norm. For any fixed signed wave $z$, averaging (1) only on the second entry gives $K(|z|^2,\lambda)$ where the first argument lists the modal powers. Compare this with $\langle F(z),A(\lambda)\rangle$ in the expansion just proved. The coefficients agree by density, so
$$
 P(z,R_\alpha)=\pi_\alpha(|z|^2).
$$
The active labels already sum to one. Unused labels have zero weight for these inputs. This derivation did not suppose that the actual detector was phase blind.

The same reasoning works if calibration occurs on a sequence accumulating at an interior brightness and positivity of these wave-to-record probabilities is independently available down to arbitrarily low brightness along that path. The averages have norm-convergent generalized power series locally analytic for $t>0$ by (2) and the isometry on the full wave family. A vanishing residual projection thus extends to the whole connected interval, after which the low-brightness proof applies. Without that extended positivity the [rotation control](labels-check.md) applies instead.

## 4. Sharp transitions, amounts and recipients

Suppose a second family of matched records has the same calibration in a wave basis related to the first by a unitary coordinate transformation $U$ acting on amplitudes. This wave geometry is supplied. No statement about mixing different physical frequencies without external work is intended. In their common probability space the two phase averages have inner product
$$
 \sum_{\alpha,\beta}\pi_\alpha(\lambda)\pi_\beta(\mu) P(R_\alpha,S_\beta).
$$
Compute it directly from (1) using wave coordinates $z,w$ with powers $\lambda,\mu$. Multiply out $e^{|\lambda|+|\mu|}$. The remaining factor is the phase average of
$$
 \exp(\bar w\cdot Uz)\ \exp(w\cdot\overline{Uz}).
$$
The first exponential has coefficient $\operatorname{per}U[\beta,\alpha]/(\alpha!\beta!)$ at $\bar w^\beta z^\alpha$ when $|\alpha|=|\beta|$ and zero otherwise. This follows by expanding each output row exponential, or by assigning repeated columns to repeated rows in all orders. The independent phase average keeps only matched monomials. Comparing coefficients gives
$$
 P(R_\alpha,S_\beta)=
 \begin{cases}
 |\operatorname{per}U[\beta,\alpha]|^2/(\alpha!\beta!),&|\alpha|=|\beta|,\\
 0,&|\alpha|\ne|\beta|.
 \end{cases}
$$
In particular, a single step in port $i$ gives output $j$ with probability $|U_{ji}|^2$. A single populated input with many steps gives a multinomial law. The occupied-input result of [35V](scramble-proof.md) now follows without separately postulating that law or equating a phase-scrambled input with a sharp ensemble. The assumptions have moved to (1), a common positive map, existence of matched sharp records and (3). Conventional quantum optics gives the same formula directly from the normalized creation operators.

**Energy requires an extra calibration.** Let a repeatable reading $R_\alpha$ have nonnegative energy $E_\alpha$ in joules independent of the incoming wave. Require that the mean at each power on the sequence equals the independently measured total wave energy $a\sum_i\omega_i\lambda_i$ at positive angular frequencies $\omega_i$. Multiply by $e^{|\lambda|}$ and compare the series $\sum_\alpha E_\alpha\lambda^\alpha/\alpha!$ with $a(\sum_i\omega_i\lambda_i)e^{|\lambda|}$. Nonnegativity and the measured finite mean give absolute convergence at a larger calibration point for the first-term argument. Therefore
$$
 E_\alpha=a\sum_i\omega_i\alpha_i .
$$
If the energy readout has extra randomness given a record, this argument identifies only its conditional mean. A battery paying zero or twice this amount with equal probabilities passes the mean check. Independent calibration on each arm is needed to identify local deposits if the label does not itself resolve where energy went. At one frequency the total action takes values $a|\alpha|$ for deterministic calibrated energy. The value of $a$ entered in (1). There is no prediction of its absolute size.

**Scope.** This is a reconstruction of matched probabilities in calibrated optical families. It still assumes that actual outcomes exist and are repeatable. It neither explains why a unique record is made nor covers arbitrary states, interacting matter, nonoptical dynamics, relativity or all measurements. The agreement of two scalar comparisons is a strong operational hypothesis, with the failures and finite costs in the [test note](labels-check.md).
