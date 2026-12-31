# 29S · Distance, composition and continuous loss of contrast

[Plain-language result](distance.md) · [Precedents and frozen protocol](distance-protocol.md) · [Numerical checks](distance.py)

## 1. Premises

For each orthogonal arrival state $|i\rangle$ a controlled marking operation produces $|i\rangle|u_i\rangle$ with a normalized pure mark. The full encoded states are orthogonal because the arrivals are. Their **marks alone** need not be orthogonal. Wait for physical duration $t\ge0$ and undo the known controlled marking. Count every trial, including failures. On the encoded span suppose the extra evolution preserves populations and multiplies each off-diagonal matrix element by the real contrast

$$
K_t(x_{ij}),\qquad x_{ij}=|\langle u_i,u_j\rangle|^2,\qquad K_t(1)=K_0(x)=1.
$$

The usual phase is compensated. Labels, common phases, embedding dimension and how a mark is described cannot affect this proposed universal law. We require continuity in time from the identity and along the subsequent evolution. We specify any further regularity as needed. No relation of t to a dimensionless selector score or sweep duration is assumed.

An equal amplitude input on n times produces $[K_t(x_{ij})]/n$ after unmarking. Positivity requires this matrix to be positive semidefinite for **every allowed list of marks**. Conversely any positive such matrix with unit diagonal is a Gram matrix of unit vectors. Attach those as unobserved extra states controlled by i. Discarding them realizes exactly the multiplier, even on inputs entangled with a reference. This is ordinary phase damping. No selection of an outcome follows from this equivalence.

Add the following demanding composition hypothesis. When the mark is a tensor product of independently interacting physical patches, the surviving contrasts multiply. Applying the very same law to the total pure mark means

$$
K_t(xy)=K_t(x)K_t(y)
$$

at fixed t, since the squared overlap of two products is the product of their squared overlaps. A theory specifying a preferred decomposition into physical contacts may reject this identification. Independently powered apparatus components need not have independent errors.

## 2. Finite counterexample without orthogonality or a Markov assumption

Let $x=(\sqrt5-1)/2$, $\cos^2\theta=x$, and take real unit vectors at angles $-\theta,0,\theta$. Then $x^2=1-x$, $\cos2\theta=2x-1=x^3$ and the outer squared overlap is $x^6$. It is nonzero. A tensor product of six identical neighboring comparisons has precisely this same squared overlap. Write $q=K_t(x)$ and $w=K_t(x^6)$. Positivity requires

$$
G=\begin{pmatrix}1&q&w\\q&1&q\\w&q&1\end{pmatrix}\succeq0
\quad\Longrightarrow\quad 1+w\ge 2q^2 .
$$

Apply the analyzer projecting onto the normalized vector $(1,-2q,1)$ after an equal three-way input. The proposed probability is $2(1+w-2q^2)/[3(2+4q^2)]$. Conversely $-1\le w\le1$ and the displayed inequality suffice, by decomposing into the symmetric and antisymmetric outer coordinates. Equivalently, the three arrows in a real Gram representation must satisfy the ordinary angular triangle inequality.

Independence plus a universal total distance gives $w=q^6$. Hence

$$
0\le q^6-2q^2+1=(q^2-1)(q^4+q^2-1).
$$

Since $|q|\le1$, either $|q|=1$ or $|q|\le\sqrt{x}\simeq.786151$. Starting from $q=1$ no continuous evolution can leave that isolated value. In particular $q=.9$ gives a **negative** analyzer probability $-.0112670$. This disproves the combined assumptions. The violation requires just one triple and the sixfold comparison. The measured 90% in the design is a hypothetical calibration point.

For the full universal claim, any $y>0$ lies above some $x^m$. By composition, $1=K_t(x^m)=K_t(y)K_t(x^m/y)$. Repeated square roots give nonnegative $K_t(y)$ and the two-input test gives $K_t(y)\le1$. Hence $K_t(y)=1$. Orthogonal marks separately give $K_t(0)=K_t(0)^2$, fixed at one by continuity from zero time. Thus the only law under all these premises is the identity. The earlier nonorthogonal contradiction is useful even when the putative law avoids exact zero overlaps.

**Assumption checks.**

* Restrict to two alternatives. Every factor in $[0,1]$ then gives a positive two-by-two matrix. A two-port check alone misses the contradiction.
* Use a fixed integer power $K=x^m$ at one step. It respects composition and positivity. A discrete succession of such steps supplies no continuous path in this family from the identity to a different power. Even arbitrarily slow positive fractional interpolation fails some finite test. At exponent $1/2$ the triple just passes and four marks at angles $j\pi/4$ fail, with eigenvalue $1-\sqrt2$. See [powers](distance-powers.csv).
* A sharp cutoff, retaining unit contrast above squared overlap 1/2 and zero below it, gives $q=1,w=0$ and fails even without composition. Assigning a separate winner discontinuously is a different detector hypothesis.
* For exponential decay the earlier [three-level constraint of Schirmer and Solomon, Eq. (26)](distance-protocol.md) gives outer rate at most four times equal adjacent rates. An independent sixfold rate violates that result too. The finite argument above does not assume exponential decay.

## 3. Keep geometry and abandon independent composition

For this section require continuity in x including the endpoints, the same formula in every finite dimension and every finite list, and positive outputs as in §1. At any fixed time, by [Schoenberg's theorem](distance-protocol.md),

$$
K_t(x)=\sum_{m=0}^{\infty} p_m(t)x^m,\qquad p_m(t)\ge0,\quad \sum_m p_m(t)=1 .
$$

Indeed on real unit vectors the sphere function $s\mapsto K_t(s^2)$ is even and positive definite in every dimension. The theorem gives a nonnegative power series in s, necessarily even. Conversely $x_{ij}^m$ is a Gram kernel for the tensor powers of $|u_i\rangle\langle u_i|$ in Hilbert–Schmidt space. This proves sufficiency for complex marks too. These auxiliary vectors describe a channel controlled by orthogonal labels. There is no assumption that an unknown nonorthogonal state can be copied.

At a fixed time, $K_t(x^2)-K_t(x)^2$ is the variance of $x^m$ under these weights. Equality for even one $0<x<1$ forces a single integer power. A weaker requirement of identical-copy composition therefore already obstructs a nontrivial continuous path under the all-dimension premises.

**Time-homogeneous semigroup.** Additionally require $K_{s+t}(x)=K_s(x)K_t(x)$. For each x, continuity in t gives $K_t(x)=e^{-t\gamma(x)}$ with $\gamma\ge0$ finite. A zero at positive time would imply zeros arbitrarily near time zero. The exponent is continuous in x by taking any fixed positive t. Then the complete family is

$$
\boxed{\gamma(x)=\sum_{m\ge1}\lambda_m(1-x^m),
\qquad \lambda_m\ge0,\qquad\sum_{m\ge1}\lambda_m=\gamma(0)<\infty.}
$$

For a direct proof, $\sum_{m\ge1}p_m(t)/t=(1-e^{-t\gamma(0)})/t\le\gamma(0)$. Take a diagonal subsequence as t decreases to zero with each $p_m(t)/t\to\lambda_m$ for $m>0$. At fixed $x<1$ the tail after m terms of the positive powers is bounded by $\gamma(0)x^{m+1}$. Thus $(K_t(x)-K_t(0))/t$ tends to both $\gamma(0)-\gamma(x)$ and $\sum_{m>0}\lambda_m x^m$. Send x up to one and use continuity to obtain the total mass. Power-series uniqueness removes dependence on the subsequence. Conversely exponentiation gives a nonnegative series of total mass one, with the required time composition. This is the compound Poisson generating function, an established classification. Rates have units of inverse time. The index m has no units of action.

**Sharp comparison.** For $l>1$, $0<x<1$, each ratio $(1-x^{lm})/(1-x^m)=1+x^m+\cdots+x^{(l-1)m}$ lies between one and $(1-x^l)/(1-x)$. Average these with weights proportional to $\lambda_m(1-x^m)$. At a nontrivial calibration $q=K_t(x)$,

$$
q^l < q^{(1-x^l)/(1-x)}\le K_t(x^l)<q .
$$

The lower endpoint of the admissible interval is attained with $m=1$ only. The upper endpoint q is a supremum approached at large m, with the rate adjusted to hold q fixed. Intermediate values follow by mixing rates. The six-patch lower endpoint is .77069273 at the chosen x and $q=.9$. The three-mark bound .62 is weaker because it needs no semigroup or all-dimension assumption.

## 4. Ordinary physics realizes the viable alternatives

Write $v_i$ for the real Hilbert–Schmidt coordinates of the mark projector, including real and imaginary parts. Then $\|v_i\|^2=1$ and $v_i\cdot v_j=x_{ij}$. Let g have independent real standard normal components. Apply phases $\sqrt{\lambda t}\,g\cdot v_i$ to the arrival alternatives. Averaging their differences multiplies coherence by

$$
\exp[-\lambda t\|v_i-v_j\|^2/2]=\exp[-\lambda t(1-x_{ij})].
$$

The physical realization needs the response vectors and a source of fluctuations. The equivalent Lindblad operators are diagonal with entries $\sqrt\lambda\,v_{i,a}$ for each real coordinate a. This is the squared-distance form of [Fagnola et al., Eq. (22)](distance-protocol.md). For the general semigroup use the direct sum of the higher tensor features scaled by $\sqrt{\lambda_m}$. It has finite squared norm and the same finite-list phase simulation exists. This provides a unitary noise explanation with **no selected arrival** throughout the stated family.

Use separate independent Gaussian vectors for the physical patches instead. The rate becomes $\sum_\ell\lambda_\ell(1-x_\ell)$. With identical contacts the six-patch result is .531441, and it is valid for that particular tensor structure. It cannot be inferred solely from the product of the overlaps. The structure has moved into the physical noise couplings. Both constructions preserve trace, individual time probabilities and overall phase freedom. If time basis populations are also energy populations the mean of that energy is unchanged. A time-bin basis need not diagonalize the physical Hamiltonian, and no general energy-conservation or reset claim is made.

## 5. Instrument, cost and independent checks

For the frozen design let the mean sign on one patch be q and on six be W. Randomly take the six-patch sign or the negative product of six fresh independent one-patch signs with equal probability. The resulting positive rate is $1/2+(W-q^6)/4$. With $W=q^6$ this is exactly one half for any fixed q. With the common geometry at the one-patch calibration it is .55981293. The [binomial design](distance-cost.csv) counts blocks in the launches field. The test uses matched binary probes for the single and composite marks. The hypothetical outer pair on the triple is related to the composite only under the distance-only premise. Measuring that triple is a separate consistency control.

If each measured sign expectation differs from its intended value by at most $\epsilon$, the final positive probability differs by at most $7\epsilon/4$ by telescoping the product. A sufficient per-sign bound is $\epsilon=4(.003)/7$. The [calibration table](distance-calibration.csv) uses Hoeffding for signs in $[-1,1]$ and a union bound for two reference means. At radius $\epsilon$, $N=\lceil 2\log(4/.01)/\epsilon^2\rceil=4,077,525$ trials per mean suffice for 99% simultaneous sampling coverage. This is a precision calculation. To certify a bias budget, include any observed deviation plus the reference uncertainty and the confidence radius within the budget. Smaller radii can require still more trials. A .01 calibration failure allowance would be additional to the conditional .01 test size.

Match phases and pointer rotations independently, characterize inverse gates and hold time, leakage, dark events and any loss of a patch. Include uncertainty in q in the alternative power budget. A shared fluctuation within the composite run, equally likely to give local signs with means .8 and 1, yields $W=(.8^6+1)/2$ instead of $.9^6$. The [drift control](distance-trials.csv) then rejects frequently despite conditionally independent contacts. A lost final pointer still entangled with the time multiplies the coherence by $\sqrt{x}$ here and strongly reduces power. Correlated repetitions invalidate the binomial design. No rejection identifies a unique microscopic cause.

[Direct solver](distance.py) exponentiates the full diagonal Lindblad generator formed from mark coordinates without using the target attenuation. The [copy test](distance-copies.csv) forms actual tensor-product vectors and uses their two-dimensional span to avoid large projector matrices. [Other cases](distance-random.csv) test 90 complex configurations, including repeated and orthogonal marks, changes of basis, independent phases and mixtures of four rates. [Euler refinement](distance-step.csv) gives a maximum error falling to $2.56\times10^{-5}$ or less at 1,024 steps. The exact exponential is used for the $10^{-9}$ identity checks. Separately, [Gaussian wave simulations](distance-sampling.csv) give .77124 with empirical standard error .00056 after 262,144 draws against .77069 predicted. The [20,000 binomial batches](distance-trials.csv) per model test nominal operating frequencies. None of these samples is physical evidence.
