# Can two laboratories test a shared phase rule?

Research note 08 · 26 December 2026 · [Earlier assumptions](../IndependentSources/README.md) · [Cavity question](../Cavity/README.md)

**Without a shared resource, separate measurements cannot in general determine the relative phase orientation.** With two extra reference systems, measurements made separately in the two laboratories can do so. The reference principle already appears in the literature. The candidate contribution here is a way to calibrate the reference using the geometry of translations, together with a sharp frequency threshold for a specified class of designs.

This question concerns the sign of a quarter-turn. Two waves can share that sign and still have unrelated phase angles. The model already uses real vector spaces, positive densities, the trace rule for probabilities and commuting translations on distinguishable factors. It does not derive these from relativity.

## 1. Formulation and impossibility with separate tests

On each factor let $J_i^T=-J_i$ and $J_i^2=-I$. Operators on different factors commute. A local mode of future causal wavevector $k_i$ translates by $\exp(J_i k_i\cdot a)$. Use $c=1$ and signature $(+---)$. Frequencies below are wavevector components, with no conversion to mechanical energy assumed.

For targets $A,B$ define

$$
K_T=J_AJ_B,\qquad \Pi^T_\pm=(I\pm K_T)/2,\qquad
f=\operatorname{tr}(\rho_T\Pi^T_+).
$$

The statement to certify is $f=0$. Equivalently, $J_A=J_B$ on the support of the target state, since $(J_A-J_B)^T(J_A-J_B)=4\Pi^T_+$. A certification should apply to the preparation actually measured, with no premise that different ways of randomizing give identical hidden densities.

**The strict local hypothesis fails.** Consider the normalized states $D_\pm=(I\pm K_T)/(d_A d_B)$, where $d_i$ are finite real dimensions. They give $f=1$ and $0$ respectively. For any real symmetric local effects $P,Q$,

$$
\operatorname{tr}[(P\otimes Q)D_\pm]
=\frac{\operatorname{tr} P\,\operatorname{tr} Q}{d_A d_B},
$$

because the trace of a symmetric matrix times a skew matrix vanishes. Any sum of product effects has the same limitation, including leaves of finite local protocols with classical communication, local ancillas and shared classical randomness. This is a statement about a single target pair with no additional shared quantum resource.

Even a ban on spacelike total translations leaves this counterexample intact for rest wavevectors $(3,\mathbf 0),(1,\mathbf 0)$. The squared norms of sum and difference are 16 and 4. Two nonparallel light rays would be different. Their difference is already spacelike.

## 2. What two laboratories could measure with a reference

Give lab A a reference $R$ and lab B a reference $S$. Use the actual four-system state $\rho$ and its target marginal $\rho_T$. No factorization between targets and references is required. Assume the labs can each perform a calibrated binary measurement of the indicated real symmetric involution,

$$
L=J_AJ_R,\qquad M=J_BJ_S,\qquad K_R=J_RJ_S.
$$

The effects in the first lab are $(I\pm L)/2$, and similarly for the second. In the representation of [note 04](../ProjectionGeometry/README.md), one realization measures the three commuting products $\Gamma_i^{A}\otimes\Gamma_i^{R}$ and multiplies their signs, with the analogous procedure at B. It requires access to both parities and calibration of the local generators against time translations. A four-label analyzer that always reports negative parity would force agreement by construction. This is a mathematical measurement specification. Its availability on a physical platform remains an assumption.

The labs compare the recorded signs afterward. All four involutions commute and $LM=K_T K_R$. Writing $\delta=\Pr[L\ne M]$ and $r=\Pr[K_R=+1]$ gives

$$
|f-\delta|\le r,\qquad r=0\ \Longrightarrow\ f=\delta.
$$

Indeed the disagreement event is the exclusive OR of the two positive-sign events. If an independent bound gives $r\le\epsilon$, then $f\le\delta+\epsilon$. Observed frequencies in a finite sample require statistical uncertainty as well. This protocol measures the target marginal in the joint experiment. Applying it to a target produced without the references would require evidence that the preparation is unchanged.

## 3. A reference calibrated by the translation spectrum

**Extra physical premise.** The free translation spectrum of the four systems has no spacelike support. This is stronger than positivity of an average and is an input to the design. An independent measurement bounding the spacelike spectral weight by $\epsilon$ would suffice in its place. Local data from the original two targets alone cannot establish this premise.

In the complexified description each $J_i$ has eigenvalues $\pm i$. Each joint sign sector therefore translates at a signed sum of wavevectors. Simultaneous sign reversal changes only the overall sign. Equal signs on $R,S$ give $K_R=-1$. Opposite signs give $K_R=+1$.

Fix a lab frame. Suppose the sum of positive target frequencies is at most $\Omega>0$ throughout the support. Write $p$ for any signed sum of any subset of the targets. Then $|p^0|\le\Omega$ and $\|\mathbf p\|\le\Omega$. Let the two future reference wavevectors be $q_i=(T_i,\mathbf u_i)$.

**Design problem.** Choose the references uniformly for all target lists within this budget, including collinear light rays. Require both conditions below.

1. Adding one reference, with either sign, to any such $p$ always gives a causal vector. Thus even applying the spectrum premise to subsystems containing just one reference cannot bias the target signs.
2. Adding the two references with opposite signs to any such $p$ always gives a strictly spacelike vector. With equal signs the result must always be causal.

The first requirement also guarantees the equal-sign part of the second. These conditions separate calibration of the reference from selection of the target. A target sign assignment already excluded by a test of the targets alone remains excluded.

### Theorem

The requirements hold exactly when

$$
T_i-\|\mathbf u_i\|\ge 2\Omega\quad(i=1,2),\qquad
\|\mathbf u_1-\mathbf u_2\|-|T_1-T_2|>2\Omega .
$$

Thus each $T_i>3\Omega$. The infimum is sharp. For any $T>3\Omega$ and unit vector $\mathbf n$, take

$$
q_{1,2}=(T,\ \pm T\mathbf n/3).
$$

These are timelike reference modes. Photons cannot serve as the references under this uniform single-reference requirement.

**Proof.** The signed sums fill $[-\Omega,\Omega]\times\overline B_\Omega$ if arbitrary target lists are allowed. For $(s,\mathbf v)$ in this cylinder, put $\lambda=(1+s/\Omega)/2$. The difference of $\lambda(\Omega,\mathbf v)$ and $(1-\lambda)(\Omega,-\mathbf v)$ is the desired vector. Omit zero terms. The extreme null examples can also be realized by splitting a single ray into two parallel rays.

For one reference the smallest possible absolute time component is $\max(0,T_i-\Omega)$ and the largest spatial norm is $\|\mathbf u_i\|+\Omega$. Both extrema can occur together. For the difference of references the largest absolute time component is $|T_1-T_2|+\Omega$ and the smallest spatial norm is $\max(0,\|\mathbf u_1-\mathbf u_2\|-\Omega)$. Comparing these gives the stated conditions. The same-sign time margin is at least $4\Omega$ before adding targets.

Finally,

$$
2\Omega<\|\mathbf u_1-\mathbf u_2\|-|T_1-T_2|
\le 2\min(T_1,T_2)-4\Omega .
$$

The displayed symmetric choice has both margins equal to $2T/3$. At equality $T=3\Omega$ an opposed reference sum can be brought onto the light cone, which the spectrum premise permits. This proves sharpness for these requirements. Relaxing the single-reference condition or tailoring the design to known target momenta changes the optimization.

**Example.** Take the rest targets above, $\Omega=4$, and reference wavevectors $(15,\pm5,0,0)$. An opposed reference pair contributes zero time component and spatial magnitude 10. Even an arbitrary target contribution within the budget leaves spatial magnitude at least 6 and absolute time component at most 4. Every opposed-reference sector is therefore excluded. Both signs of the rest targets remain allowed with the aligned references. The measured disagreement distinguishes them. Wave packets work if the margins hold over the full joint support.

### What this would and would not explain

The spectral premise gives $r=0$ by excluding every opposed-reference sector. Agreement of the two measured signs would then imply a shared target orientation. With imperfect spectral exclusion, $r$ is bounded by the total spacelike weight. There is no derivation that the labs **must** agree. The design deliberately permits either target sign. The references carry a shared orientation in the real description, even if the sources have no common emission event. Preparing and calibrating them using only unassisted separate operations has not been shown.

## 4. Originality assessment

| Step | Relevant prior work | Assessment |
|---|---|---|
| Product measurements miss the sign | [Wootters, equations (23)–(24)](https://arxiv.org/pdf/1007.1479#page=9) and [Hardy & Wootters, §4.4](https://arxiv.org/pdf/1005.4870#page=10) | Known failure of local tomography in real quantum theory |
| Support of a common quarter-turn | [Douglas, theorem 3.2 and remarks 3.3–3.4](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=4) | Explicit in a 2026 manuscript |
| An oriented pair supplies the missing sign | [Zhang, 2026 preprint, abstract](https://doi.org/10.5281/zenodo.21926013) | Already proposed for two rebits. The error inequality follows from ordinary event algebra |
| Comparing signs using a relativistic reference | [Pedro, p. 28](https://arxiv.org/pdf/1309.5280#page=28) | An earlier comparison uses the sign of the inner product with a massive reference |
| Two reference wavevectors with the two uniform requirements above | [Earlier spectrum comparison](../PRIOR_ART.md#51-independent-boosts-and-relative-signs) | No direct match located for this calibration and sharp threshold. The cone inequalities are elementary. Any distinctive contribution is the formulation and its use in a measurement protocol |

The strict hypothesis has a counterexample. The conditional measurement design is narrower. It makes no new prediction against ordinary complex quantum mechanics. [Exact algebra checks](../checks_phase_cavity.py) accompany the proof.
