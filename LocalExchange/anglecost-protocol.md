# 83O · Can we turn a small cancellation error into a conditional entropy budget with infinitely many photon levels?

2 January 2027 UTC · [Source 579e3132](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/579e31324237591305e015b029fa87504c784513) · [Plan](../RESEARCH_PLAN.md)

## Before analysis

To make [83N](sourceprice.md) finite, compare the actual reference and the same fraction reconstructed by attenuation of the other arm, including an arbitrary inaccessible memory. The angle between these purifications can be small while the accessible oscillator has unbounded support. Seek a uniform bound linear in angle on $S(X|M)$, in nats, involving only a mean photon budget for $X$. Seek logarithmic growth at high energy. Count the dimension of the memory separately. Use a number-resolved bound on the variance of conditional information, then compare with a direct truncation argument. An angular bound with an unspecified diverging number cutoff fails this goal. The desired application to source purity can be tested separately.

## Prior work and limits of search

* [Tan and Tan, Theorem 1, Eq. (1) and limit below, Lemma 2, discussion of Eq. (12)](https://arxiv.org/pdf/2610.25299#page=2), October 2026 preprint, already control fully quantum conditional entropy by twice the angle times $\operatorname{arcosh}d_X$ in the von Neumann case, including infinite memory. Their purification path and variance method are prior. [Liu et al.](https://doi.org/10.1103/PhysRevA.107.022426), published, previously addressed quantum-classical conditioning. [Berta et al., concluding discussion](https://arxiv.org/pdf/2607.24687#page=5), preprint, distinguish angular and energy-constrained questions from their sharp trace-distance result.
* [Winter, Meta-Lemma 17](https://arxiv.org/pdf/1507.07775#page=8), [published](https://doi.org/10.1007/s00220-016-2609-8), gives energy-dependent uniform continuity by trace distance, sufficient also for passage from cutoffs to the full oscillator. Its error has extra small-distance factors relative to a linear angular bound. The target here has unbounded $d_X$, a single nondegenerate number ladder and arbitrary quantum side information. Searches followed the references of Tan and Tan and looked for later citations. Indexing for recent papers is incomplete. No originality claim.
* For the next step, [De Palma, Trevisan and Giovannetti, Theorem 1, Eq. (II.8)](https://arxiv.org/pdf/1605.00441#page=2), [published](https://doi.org/10.1109/TIT.2016.2621748), minimize output entropy for fixed input entropy of one-mode attenuation. [Piccione et al., Theorem 1](https://arxiv.org/pdf/1904.02778#page=5), [published](https://doi.org/10.1103/PhysRevResearch.2.022057), minimize energy for fixed Schmidt spectrum. Neither requires exclusion of the joint ground state or an imperfect cancellation test. The log includes these related searches.

## Attempts to disprove

Compare random finite-dimensional noncommuting pairs, purifications with hidden systems, close thermal states, and a family with increasing photon cutoff and opposite signs of conditional entropy. Check analytic tangent versus centered differences and a separate spectral decomposition of the second moment. Require agreement within $10^{-6}$ for well-conditioned slopes, $10^{-9}$ for finite spectral identities. Seek counterexamples to using a mean as a dimension by direct substitution, and to removing the energy assumption. Test $x=1/2$ in the quiet-port geometry, then $1/4,2/3$. Compare a finite count-derived angle with the analytic idealization. Numerical examples test the lemma, not fundamental physics.

## Search log

~~~text
"conditional entropy power inequality" "memory" beam splitter Trevisan De Palma thermal side information EPI entropy
"strong data processing" "attenuator" Gaussian channels with fixed input state thermal mutual information quantum memory energy constrained complete
"strong data processing" "pure loss" quantum attenuator channel thermal reference contraction conditional entropy power inequality
"thermal attenuator" completely bounded modified logarithmic sobolev inequality quantum Gaussian memory De Palma bosonic loss
"entropy of purification" approximate symmetric subspace entropy of purification continuity approximate degradable subspace channel bound
"quantum-limited attenuator" thermal quantum Petz map inverse Gaussian recovery explicit formula gain
"quantum-limited amplifier" "Petz recovery" thermal states pure loss Gaussian attenuator bosonic channel formula gain reference mean
"conditional entropy" Fannes Winter Shirokov energy-constrained continuity bounds oscillator memory improvements tight same marginal
"approximate recovery" "thermal" bosonic conditional mutual information beam splitter strong data processing quantum-loss channel relative entropy contraction
"thermal state" "strong data processing" attenuator relative entropy Gaussian channel memory quantum information contraction coefficient
"Gaussian" recovery Petz fixed point composite "beam splitter" thermal Gibbs quantum noise oscillator
"self-testing" two mode squeezed state continuous variable untrusted source thermal photon number detection vacuum phase conjugator channel
"constrained minimum output entropy" "Holevo" pure-loss thermal input entropy strong data processing relative entropy contraction De Palma
"thermal" "contraction coefficient" "quantum-limited attenuator" relative entropy minimum output entropy constrained bosonic Gaussian Fock attenuator
"strong data processing" "Holevo" thermal Gaussian attenuator quantum-limited entropy contraction quantum optical classical ensembles De Palma logarithmic Sobolev
site:arxiv.org "strong data processing" "bosonic" thermal reference quantum relative entropy contractivity attenuation contraction Gaussian entropy Gao
site:arxiv.org entropy "attenuator" "minimum output entropy" state entropy mean Gaussian De Palma beamsplitter theorem
site:arxiv.org "relative entropy" "Gaussian" "contraction" "attenuator" energy constrained De Palma thermal state strong data processing quantum information
site:arxiv.org "contraction coefficients" "quantum Gaussian" relative entropy fixed point Hirche bosonic
site:arxiv.org "strong data" "Gaussian channels" "contraction" relative entropy state dependent thermal states non Gaussian
"classical" "quantum" "conditional entropy" cq trace distance tight continuity Wilde Alhejji binary information entropy Alicki
"entanglement of purification" "self-testing" purification entanglement lossy beam splitter robust entanglement input thermal distillation energy
"robust" "purification" "self-testing" "thermal" "two-mode squeezed" bosonic beam splitter source rigid entangled joint phase information
"Recovery of optical losses" Petz map optical boson noise pure loss Petz arXiv thermal beamsplitter
"attenuator" "relative entropy" "thermal" De Palma Gaussian constrained minimum entropy convexity contraction one mode input energy slope bosonic
site:arxiv.org "minimum output entropy" convex function g entropy beam splitter thermal memory attenuator Gaussian optimizer increasing entropy derivative
site:arxiv.org "energy constraints" Winter conditional entropy continuity bipartite Lemma 17
site:arxiv.org "conditional entropy" "energy" continuity bound optimal Shirokov oscillator conditional entropies 2025
"entanglement" "minimum energy" entanglement entropy pure states passive Schmidt coefficients energy entangled thermal states oscillator maximum
"entangled states" "minimum energy" entanglement at fixed energy passive states ergotropy orthogonal ground state two-mode squeezed vacuum
"maximally entangled" pure bipartite "energy" ground state orthogonal energy constrained entanglement Gibbs pure states passivity
"strong data processing" "bosonic" "Gaussian states" relative entropy contraction coefficient thermal reference attenuator Lami Hirche Reeb entropy
"conditional mutual information" "measurement" entanglement of purification near symmetric minimum entropies quantum channel extension bounds robust
"thermal" "entanglement of purification" "stability" near optimal purification quantum symmetric subspace entropy inequality entanglement rigidity optical channel
"entropy constrained" "contraction coefficient" quantum attenuator relative entropy De Palma entropy strong data processing PRL output vacuum
"entanglement entropy" "fixed energy" pure states "minimum" entanglement entropy nondegenerate constraint bipartite ground state orthogonal energy
"arxiv" "Energy bounds for entangled states" entanglement energy Piccione theorem
"arxiv" "Wilde" "conditional entropy" Lipschitz angular distance continuity bounds finite classical reference quantum conditional entropy Marwah
"conditional entropy" "angular distance" "Lipschitz" general quantum conditional entropy 2026 bounds
"conditional entropy" "Bures angle" continuity bound 2026 quantum angular distance arxiv unbounded systems
"energy" "Lipschitz continuity" "conditional entropy" oscillator Bures quantum memory angular distance finite energy
"continuity bounds" "conditional entropy" finite energy infinite dimensional angular distance oscillator quantum 2026 conditional entropy Lipschitz
"bosonic" "fixed energy" "conditional entropy" Lipschitz entropy quantum memory finite variance varentropy quantum continuity bound
"conditional entropy variance" "energy" Gibbs upper bound conditional varentropy dimension infinite quantum systems bosonic mean
"quantum conditional entropy variance" upper bound dimension sharp varentropy conditional Tan Dupuis finite dimension classical quantum
"angular distance" "conditional entropy" Lipschitz "infinite" dimension finite energy oscillator Marwah Tan 2026 conditional variance
"quantum conditional entropy" "fidelity" continuity tight angular distance energy-constrained infinite dimensions 2026 Tan bound arxiv conditional entropy
"entropy" "Lipschitz" "energy-constrained" mean photon number fidelity Bures conditional entropy oscillator entanglement Lipschitz constant infinite
"conditional entropy" "variance" "conditional varentropy" quantum joint state Renyi entropy maximal energy quantum relative entropy variance bound
"Fully quantum fidelity-based entropic continuity bounds" follow up "energy" conditional entropy dimension generalization
"quantum conditional entropy variance" dimension bound tight arxiv conditional entropy variance 2026
"conditional entropy" "varentropy" Lipschitz quantum entanglement dimension free angular distance entropy derivative Renyi entropy memory
"angular distance" "continuity" conditional entropy tight Tan Nov 2026 fully quantum angular conditional entropy arxiv
"entropy" "energy constraints" "Bures" "Lipschitz" oscillator optimal continuity bounds quantum Shirokov conditional entropy
~~~
