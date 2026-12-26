# How much of the phase argument has been done before?

Literature comparison · 26 December 2026 · [Original minimum rule](RELATED_WORK.md) and research notes 04–07

**Follow-up on the two formalized proposals.** [Note 08](PhaseReference/README.md) gives a local counterexample and a conditional reference design. [Note 09](Cavity/README.md) identifies obstructions to the degree argument itself and derives a lower bound for the error of a single smooth pullback. These findings change the starting point for the earlier factor-of-four question. The spectrum in §1 is the paper's stated result and its derivation is disputed in note 09. The specific threshold and cavity estimate are candidates for review, with priority unconfirmed.

**I could not establish originality for any of the six proposals as stated.** The [comparison below](#5-originality-review) revises the initial assessment of note 06. Searching for the mathematical steps separately turned up precedents in field theory, convex geometry and classical communication. There is a difference between a previously posed problem, a known method applied to a new setting and an original solution.

This review compares the premises, mathematical result and physical interpretation separately. A different derivation of a known formula may clarify the physics. Numerical reproduction of the formula does not establish a new physical prediction.

## 1. The proposed winding experiment already has a close precedent

In [A. F. Rañada, *Interplay of topology and quantization*](https://arxiv.org/pdf/quant-ph/0303033), Physics Letters A **310**, 434–444 (2003), the author represents electromagnetic fields through maps with additional global structure. For monochromatic radiation in a cubic cavity he proposes, in equation (35),

$$
U=\frac{d}{4}\hbar\omega.
$$

Here $d$ is the integer degree of a map between two spaces with symmetry identifications, called orbifolds. It is a more elaborate invariant than the winding of one oscillator. Three separate issues matter.

- **Allowed values.** The discussion immediately after (35) explicitly leaves open why $d$ should be divisible by four. The [2012 account by Arrayás, Trueba and Rañada](https://inspirehep.net/files/940ede489620d03fc03c0350db0430c7), equation (11), still gives $n=d/4$. I found no later resolution in the sources checked. The formula by itself does not demonstrate that every integer $d$ is realizable.
- **Energy spacing.** With zero excitation as the origin, the usual single-mode excitation energies are $n\hbar\omega$. A complete match would need the allowed degrees to give the required ladder. For energy differences the corresponding test is on $\Delta d$. Divisibility alone need not give every level, and the existence of solutions is distinct from which transitions dynamics permits.
- **Scale.** The conversion from the topological fields to electromagnetic fields around equation (1) already involves $\hbar$ in physical units. Even a solution to the factor-of-four question would leave the origin of the action scale to explain.

There is a quick control for [our classical mode](LocalPhase/README.md). Multiply both fields of a nonzero Maxwell mode by $\lambda>0$. Its phase winds the same number of times in a period, while $U/\omega$ changes by $\lambda^2$. Any proposed integer that is unchanged throughout this family cannot determine the action. A stronger model must explain exactly which rescaled fields cease to be admissible or where the proposed invariant becomes undefined. Note 09 examines the global assumptions separately.

[Wernli, *Six lectures on Geometric Quantization*](https://arxiv.org/pdf/2306.00178), theorem 16 and equations (87)–(88), gives the wider mathematical context. The integrality of symplectic flux in prequantization and the Bohr–Sommerfeld condition on a closed orbit are distinct. The latter involves trivial phase holonomy for a specified connection. Its action scale is already present. Mere closure of a classical orbit supplies neither condition.

## 2. An exact match for the shared phase projector

For the local quarter-turns $J_i^2=-I$ on different factors, [note 06](IndependentSources/README.md) used

$$
\Pi^{(n)}=\prod_{j=2}^{n}\frac{I-J_1J_j}{2}.
$$

The following references establish the historical overlap.

| Reference | What is already there |
|---|---|
| [Doran, Lasenby, Gull, Somaroo and Challinor, *Spacetime algebra and electron physics*](https://arxiv.org/pdf/quant-ph/0509178), §9.1, (9.8)–(9.17) | The 1996 work, archived in 2005, gives the two-body and many-body projection in geometric algebra. It explicitly requires a common imaginary operation to represent standard quantum mechanics. |
| [Myrheim, *Quantum mechanics on a real Hilbert space*](https://arxiv.org/pdf/quant-ph/9905037), §5, (38)–(40), 1999 preprint | The two complementary projectors $(I\mp J_AJ_B)/2$ and the many-factor construction in real Hilbert space. His subspace labelled plus corresponds to our $K=-1$. |
| [Havel and Doran, *Interaction and Entanglement in the Multiparticle Spacetime Algebra*](https://arxiv.org/pdf/quant-ph/0106063), (4)–(7), 2001 | The same projector and the reduction from $4^n$ real dimensions to $2^{n+1}$. |
| [Barnum, Graydon and Wilce, *Composites and Categories of Euclidean Jordan Algebras*](https://arxiv.org/pdf/1606.09331), §6.3, 2020 | A related universal composite contains two copies of the usual complex composite under different algebraic assumptions. |

### The question that remains for independent sources

[Moretti and Oppio](https://arxiv.org/abs/1611.09029) derive a Poincaré-invariant complex structure, unique up to sign, for an elementary relativistic system under representation and mass assumptions. [Frembs and Döring](https://arxiv.org/pdf/2204.11471) study compatible orientations of composite quantum dynamics using a different set of assumptions. [Renou et al.](https://arxiv.org/abs/2101.10873) and [Weilenmann, Gisin and Sekatski](https://arxiv.org/abs/2502.20102) show why the precise independence and composition assumptions matter in real quantum networks.

The two routes in note 06 use distinct assumptions. Section 5 compares each route with results that cover its central step.

1. Requiring a causal total translation spectrum under independent changes of source motion excludes mixed relative signs. This is stronger than ordinary covariance under a common change of frame.
2. Requiring pure local tests to remain certain and equivalent local mixtures to give identical joint densities fixes a single mixture weight for the two sectors. One pair of momentum patches with a forbidden difference then fixes that weight throughout a coherent family.

Both lead to a known target. The second assumes equality even of unobserved sector weights. The first requires physical closure under independent changes of motion. [Note 07, §5](LocalPhase/README.md#5-consequences-for-the-earlier-derivation) explains why the translation spectrum should be expressed in wavevectors unless a common energy conversion has been justified. A mechanical mass inequality alone can give a different sign.

## 3. Local phase, energy and the universality argument

The broader geometric program is well established. [Ashtekar and Schilling](https://arxiv.org/abs/gr-qc/9706069) formulate quantum states and evolution using symplectic and metric geometry. Such an equivalent description leaves open which physical principles would force that geometry.

| Claim from [note 07](LocalPhase/README.md) | Assessment and closest source |
|---|---|
| A real light mode carries a quarter-turn related to time translation. | Standard classical wave mathematics. [Corichi, §IV.D](https://arxiv.org/pdf/physics/9804018) constructs a complex structure from the time generator on classical Maxwell solutions. The paper compares it with field duality. Our four-coordinate example is pedagogical. |
| For a fixed light portion, energy and frequency transform together. | [Einstein, 1905, §§7–8](https://sites.pitt.edu/~jdnorton/teaching/Einstein_graduate/pdfs/Einstein_STR_1905_English_reset.pdf). This concerns changes of observer, leaving the scale free across different preparations. |
| Classical wave energy equals frequency times action. | [Dodin and Fisch, 2012](https://doi.org/10.1103/PhysRevA.86.053834), equations (22) and (32)–(33), separate the action density from the definition of photon density. The classical law permits continuous action. |
| Lorentz covariance can force a particle's momentum to be proportional to its wavevector. | [Logiurato, equations (37)–(39)](https://arxiv.org/pdf/1208.0119) examines the possible mass dependence of the proportionality constant. Assigning each particle a wave is already an input. |
| Wave matching and momentum conservation constrain the common scale. | [Schrödinger on the Compton effect, 1927](https://doi.org/10.1002/andp.19273870210), equation (7), relates four-wave matching to energy and momentum conservation with a common constant. [Fischbach, Greene and Hughes, 1991](https://doi.org/10.1103/PhysRevLett.66.256) examine species-dependent constants and the conservation laws. [Sahoo, §V, theorem 2](https://arxiv.org/pdf/quant-ph/0301044) obtains a unique constant from consistency of composite Hamilton algebras. These premises differ from the scattering exercise. |

Even the algebraic trick in the scattering argument has precedent. Combining weighted and unweighted momentum conservation forces universal couplings in Weinberg's soft-graviton argument, reviewed [here, §2.2.2](https://arxiv.org/pdf/1007.0435). The physical quantities and rationale for the weights are different. In our example a second harmonic permits unequal scales. The universal factor therefore depends on matching one fundamental phase per leg. Treat the exercise as a synthesis and a check of assumptions.

## 4. Earlier tests and outcome selection

- **[Note 04](ProjectionGeometry/README.md).** For the optical background see [van Dijk et al. on the Pancharatnam phase](https://pubmed.ncbi.nlm.nih.gov/20808404/). [Batle et al., equation (3)](https://arxiv.org/pdf/2405.03013) use the four Bell sign patterns in a score summed over six permutations. Their network test has different assumptions. The fixed-station calculation reduces to a known classical coding bound and a standard rule for accepting or rejecting trials, as shown below.
- **[Note 05](SourceInteraction/README.md).** The sum and difference frequencies follow immediately once the two sectors and additive free generators are given. The parent conversion and finite pulses illustrate how one sector can be populated. I found no exact match for that particular simulation. Its physical relevance still requires a source-specific model.
- **[The original minimum rule](RELATED_WORK.md).** [Oliynyk, equation (4.10)](https://arxiv.org/pdf/quant-ph/0504019) gives an equivalent comparison for the winning region. [Kadri's preprint](https://arxiv.org/abs/2612.10051) explicitly treats the smallest backward-to-forward share ratio. None of the later phase calculations establishes that a physical future boundary is needed.

## 5. Originality review

I compared the assumptions, the mathematical step and the conclusion of each proposal. Finding the same number elsewhere only counts as evidence of overlap if the problems can be related explicitly. Conversely, failing to find the exact apparatus or wording is weak evidence of originality.

| Proposal | Closest overlap | What remains unestablished |
|---|---|---|
| Independent changes of source motion select a shared phase operation | Known Lorentz spectrum argument and known projector | Priority for this combination of assumptions or its finite set of boosts |
| A forbidden pair of wave packets fixes the phase sector throughout a family | The constant-weight step follows from a theorem on positive maps | Priority for the spectral application or the full joint-state proof |
| Four labels give a minimum error of $1/6$, with a loss correction | A three-bit random access code and optimal rejection at fixed coverage | Priority for the specific optical implementation |
| The cavity degree must be divisible by four | Rañada explicitly posed this problem in 2003 | A proof or an admissible counterexample |
| Shared phase restricts the cavity maps | The construction already uses duality and a quarter-period shift | A distinct restriction defined on the maps themselves |
| Geometry fixes an absolute action per excitation | Earlier work explicitly discusses the missing scale | An independent mechanism fixing the scale in this model |

### 5.1 Independent boosts and relative signs

[Haag, *Local Quantum Physics*, second edition (1996)](https://doi.org/10.1007/978-3-642-61458-3), §II.5.4, theorem 5.4.1 and the discussion of (II.5.20), gives the decisive geometric step. In an additive Lorentz-invariant spectrum, combining future and past contributions from the allowed orbits produces spacelike sums. See also [Wightman, theorem 12](https://inspirehep.net/files/9cbbb33cfc8b89bea2fdd05ee716b145) on spectral additivity and [Pedro, p. 28](https://arxiv.org/pdf/1309.5280#page=28) on comparing energy signs with a massive reference in a real formulation.

Haag obtains additivity from clustering. [Note 06, §2](IndependentSources/README.md#2-first-route--change-the-sources-independently) instead assumes that changing one input's motion preserves the relative sign and the resulting preparation remains admissible. A real rotation already has both conjugate frequencies. The question concerns which **relative** signs can occur when composing factors. The opposite sector contains differences $k_A-\Lambda k_B$, some of which become spacelike. The shared sector contains sums of future vectors and their overall negatives. This is how the older argument connects to the projector in §2.

Haag does not state this projector result or the six-boost bound for a bounded frequency ratio. I found no exact match for the finite bound. It is an estimate under the same preparation assumption and supplies no independent justification for that assumption.

### 5.2 Why a single forbidden pair is enough

[Barnum and Wilce, *Information Processing in Convex Operational Theories*, theorem 1 in the preprint](https://arxiv.org/pdf/0908.2352#page=6) show that a positive linear map taking each pure ray into itself acts by a single nonnegative multiplier on each irreducible component of the state cone.

Here is the reduction for [note 06, §4](IndependentSources/README.md#4-which-composition-does-this-determine). Work in a finite coherent family and fix the second input $\sigma$. Take the opposite-sector block of the joint preparation, discard the second system and average over the local quarter-turn.

$$
M_\sigma(\rho)=\mathcal{T}_A\left(\operatorname{Tr}_B\left[\Pi_+F(\rho,\sigma)\Pi_+\right]\right),
\qquad \mathcal{T}_A(X)=\tfrac12(X+J_A X J_A^T).
$$

The trace is exactly the opposite-sector weight. Separate affinity gives a positive linear extension by setting $M_\sigma(X)=(\operatorname{tr}X) M_\sigma(X/\operatorname{tr}X)$ for each nonzero positive $X$ and $M_\sigma(0)=0$. For $\rho=P_u/2$, certainty of the local ray test confines the first system to the plane $P_u$. The sector projector commutes with that test. The average therefore gives $M_\sigma(P_u/2)=f(u,\sigma)P_u/2$. The cone of local positive matrices commuting with $J_A$ is isomorphic to the irreducible cone of complex positive semidefinite matrices. The theorem makes $f$ independent of $u$. Exchanging the roles of the systems removes the dependence on the other input.

Consequently, if one pair has zero opposite-sector weight, so does every pair in the family. This deduction concerns the **weight**. The choice of spectral witness and the formula for the entire joint density require additional arguments. The reduction also retains the assumption that equivalent mixtures give identical joint densities. Merely agreeing on local statistics would leave the hidden weight unconstrained.

### 5.3 Why the four-label error and loss curve recur

In [note 04, §3](ProjectionGeometry/README.md#3-a-test-of-how-two-systems-fit-together), the averaged states $(I+tS_i)/N$ commute. Any station is therefore equivalent on this ensemble to reading a common eigenvalue triple and then using a classical randomized rule. Compare [Ballester, Wehner and Winter, p. 2](https://arxiv.org/pdf/quant-ph/0608014#page=2).

All seven nonidentity products of distinct $S_i$ have zero trace. The single factors have traceless local generators, and the double and triple products have skew local factors. Expanding the joint eigenprojectors thus gives equal weights for all eight sign triples under the uniform prior. The checked axis is uniform and independent of the triple.

The station must encode three bits using one of four messages. The receiver reads the requested bit from that message. [Piveteau et al., immediately after (11)](https://arxiv.org/pdf/2205.09602#page=4) give the optimal classical success probability $5/6$ even with unrestricted two-bit messages. Our parity constraint attains it. Half the words are legal and the rest need exactly one sign flipped. The two conditional error rates are therefore $0$ and $1/3$.

At report rate $\eta$, accepting the lower-risk trials first is the optimal fixed-coverage rule of [Franc, Průša and Voráček, theorems 5–6](https://www.jmlr.org/papers/volume24/21-0048/21-0048.pdf#page=8). With equal mass on those two risks, the conditional error is

$$
P(\text{error}\mid\text{report})_{\min}=\frac{\max(0,\eta-1/2)}{3\eta},\qquad 0<\eta\le 1.
$$

The identification uses the trusted input distribution and the single fixed station. It gives no general bound on all real formulations of quantum mechanics.

### 5.4 The three cavity proposals

**Divisibility.** Rañada asks the exact question about $4\mid d$ immediately after (35). An original solution could still be possible. The references in §1 establish the question and its persistence in a later presentation.

**A shared phase condition.** In [Rañada's equation (27)](https://arxiv.org/pdf/quant-ph/0303033#page=11) one of the two scalar maps is already shifted by a quarter period. The two scalars represent one electromagnetic field and its dual. The shared quarter-turn in note 06 acts on two independently prepared systems. A time shift of one map and equality of two phase generators have different mathematical meanings. No correspondence between them has been defined here.

A precise claim would need to specify which maps pass a new, physically justified condition, explain how the condition respects equivalent representations of the field, and show that it changes the allowed degrees. For the proposed application, the key targets would be to rule out $d$ outside $4\mathbb Z$ while retaining a nonzero solution with $d=4$. This would still leave the rest of the spectrum and normalization to explain. Stipulating divisibility would assume the desired result.

**The action scale.** [Rañada, *Topological electromagnetism* (1992)](https://doi.org/10.1088/0305-4470/25/6/020) explicitly introduces a constant with units of action on dimensional grounds. The 2003 construction uses $\hbar$ in (1). Requiring the same conversion across species still permits rescaling all conversions together. An independent result would have to relate the action to other specified physical inputs without inserting the same scale in the field normalization.

Related recent work includes [Schmidt on quantum orientation and composition](https://arxiv.org/abs/2607.04899) and [Haj Yousef, questions 17.9–17.10](https://doi.org/10.20944/preprints202605.1526.v1) on interaction-induced orientation and the universality of action per radian. The latter is a non-peer-reviewed preprint cited as evidence that these questions have been posed. Neither citation establishes the proposed condition on cavity maps.

### Scope of this review

This targeted search covered paper texts, scholarly indexes, journal records and preprints, including English and Spanish searches for follow-ups to the cavity calculation. It looked for equivalent statements under spectral additivity, nondisturbing positive maps, random access codes, classification with rejection, topological electromagnetism and phase orientation. It cannot exclude an earlier equivalent treatment. No new simulations were needed for the comparison. The existing notes give no experiment that distinguishes the selected composition from conventional complex quantum mechanics.
