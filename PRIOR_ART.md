# How much of the phase argument has been done before?

Literature comparison · 26 December 2026 · [Original minimum rule](RELATED_WORK.md) and research notes 04–07

**Most of the structures are established.** The clearest exact match is the projector identifying the imaginary units of several real systems. The closest match to our proposed next step is a 2003 paper on the topological quantization of light in a cavity. The narrowest question worth checking further in our present work is which assumptions force the shared projector for independent preparations.

This review compares the premises, mathematical result and physical interpretation separately. A different derivation of a known formula may clarify the physics. Numerical reproduction of the formula does not establish a new physical prediction.

## 1. The proposed winding experiment already has a close precedent

In [A. F. Rañada, *Interplay of topology and quantization*](https://arxiv.org/pdf/quant-ph/0303033), Physics Letters A **310**, 434–444 (2003), the author represents electromagnetic fields through maps with additional global structure. For monochromatic radiation in a cubic cavity he obtains, in equation (35),

$$
U=\frac{d}{4}\hbar\omega.
$$

Here $d$ is the integer degree of a map between two spaces with symmetry identifications, called orbifolds. It is a more elaborate invariant than the winding of one oscillator. Three separate issues matter.

- **Allowed values.** The discussion immediately after (35) explicitly leaves open why $d$ should be divisible by four. The [2012 account by Arrayás, Trueba and Rañada](https://inspirehep.net/files/940ede489620d03fc03c0350db0430c7), equation (11), still gives $n=d/4$. I found no later resolution in the sources checked. The formula by itself does not demonstrate that every integer $d$ is realizable.
- **Energy spacing.** With zero excitation as the origin, the usual single-mode excitation energies are $n\hbar\omega$. A complete match would need the allowed degrees to give the required ladder. For energy differences the corresponding test is on $\Delta d$. Divisibility alone need not give every level, and the existence of solutions is distinct from which transitions dynamics permits.
- **Scale.** The conversion from the topological fields to electromagnetic fields around equation (1) already involves $\hbar$ in physical units. Even a solution to the factor-of-four question would leave the origin of the action scale to explain.

There is a quick control for [our classical mode](LocalPhase/README.md). Multiply both fields of a nonzero Maxwell mode by $\lambda>0$. Its phase winds the same number of times in a period, while $U/\omega$ changes by $\lambda^2$. Any proposed integer that is unchanged throughout this family cannot determine the action. A stronger model must explain exactly which rescaled fields cease to be admissible or where the proposed invariant becomes undefined. Rañada's global assumptions deserve a separate check before applying this control to his model.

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

I did not locate a direct match for either of the following arguments in that literature.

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

- **[Note 04](ProjectionGeometry/README.md).** For the optical background see [van Dijk et al. on the Pancharatnam phase](https://pubmed.ncbi.nlm.nih.gov/20808404/). [Batle et al., equation (3)](https://arxiv.org/pdf/2405.03013) use the four Bell sign patterns in a score summed over six permutations. Their network test has different assumptions. I found no exact match for our fixed-station, trusted-preparation $1/6$ error calculation including losses. It remains a restricted counting result.
- **[Note 05](SourceInteraction/README.md).** The sum and difference frequencies follow immediately once the two sectors and additive free generators are given. The parent conversion and finite pulses illustrate how one sector can be populated. I found no exact match for that particular simulation. Its physical relevance still requires a source-specific model.
- **[The original minimum rule](RELATED_WORK.md).** [Oliynyk, equation (4.10)](https://arxiv.org/pdf/quant-ph/0504019) gives an equivalent comparison for the winning region. [Kadri's preprint](https://arxiv.org/abs/2612.10051) explicitly treats the smallest backward-to-forward share ratio. None of the later phase calculations establishes that a physical future boundary is needed.

## 5. What to investigate before claiming a contribution

**The strongest candidate within these notes is the selection argument in note 06.** The useful comparison is between the extra assumptions needed to select a known projector. In particular, can one replace equality of the full prepared density, including hidden sectors, with a requirement involving only independently measurable operations? A direct counterexample would also be informative.

**For topology, start with the admissible fields in Rañada's model.** Check the global map, boundary conditions and normalization independently. Determine which degrees occur for nonzero fields and whether the excitation differences recover the full observed spacing. The simple amplitude rescaling test already rules out using oscillator winding alone.

This was a targeted search of paper texts, scholarly indexes, journal records and preprints. I checked the equations and assumptions cited above where accessible, and looked for follow-ups on the factor of four, including English and Spanish searches. Absence of an exact match here does not establish priority. I found no experiment in these notes that distinguishes the proposed composition from conventional complex quantum mechanics.
