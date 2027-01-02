# 83N · Does a minimum input budget force an entangled source behind the dark port?

2 January 2027 UTC · [Source 661900e1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/661900e1320f647deeabd9faad598717a90931af) · [Plan](../RESEARCH_PLAN.md)

## Target

Keep a single use of a fixed local quantum channel $A\to B$ with an isolated reference $R$, as in [83M](quietpurity.md). No preshared channel ancilla with the source and no extra signal mode. At the final passive splitter send the smaller fraction of the bright mode towards the reference when undoing the splitter. Require exact vacuum in the orthogonal mode. Permit arbitrary mixed input to $R,A$ of finite energy. Is $S(A)\ge S(R)$? Does equality require a pure original pair, even though the two returning beams can be separable? With a separately verified thermal reference, compare mean input energy to its value for a two-mode squeezed pair. Try to break uniqueness by shifting number-dependent phases and by dropping the strict imbalance. Distinguish a mathematical purification from spacetime holography.

## Closest results

* [Terhal et al., Definition 1 and Eqs. (4)–(6)](https://arxiv.org/pdf/quant-ph/0202044#page=2), [published](https://doi.org/10.1063/1.1498001), already give the minimum over purifications and a channel formulation. [Christandl and Winter, Proposition 7 and Lemma 9](https://arxiv.org/pdf/quant-ph/0501090#page=5), [published](https://doi.org/10.1109/TIT.2005.853338), compute the answer on the symmetric or antisymmetric subspace by weak monotonicity and give monotonicity under local operations. The **value** for our unequal splitter can also follow by attenuating one beam to give equal splitting. Credit that step. The open inference is what exact equality entails about the earlier source and the full local channel. Check infinite-dimensional hypotheses.
* The equality case for relative entropy data processing and [Junge et al., Theorem 2.1](https://arxiv.org/pdf/1509.07127#page=5), [published](https://doi.org/10.1007/s00023-018-0716-0), give recovery on separable Hilbert spaces. [Lami, Das and Wilde, Theorem 1](https://arxiv.org/pdf/1702.04737#page=4), [published](https://doi.org/10.1088/1751-8121/aaad26), give the Gaussian recovery map. [Shirokov and Shulman, Eq. (10) and preceding Gaussian criterion](https://homepage.mi-ras.ru/~msh/download/cmp-2015.pdf#page=6), published, discuss zero-error capacity. Look for a short proof directly from the complementary vacuum loss channel.
* [Takayanagi and Umemoto, conclusion](https://arxiv.org/pdf/1708.09393#page=6), [published](https://doi.org/10.1038/s41567-018-0075-2), propose an association with a bulk cross section in a holographic setting. No such bulk structure has been assumed here. [83L](darkprobe-protocol.md) covers the trusted input test. Searches included factorizations, entanglement of purification, loss channels, holography, recovery and entropy contraction. Citation coverage incomplete, no precedence claim.

## Controls

Use $x=\alpha/(1-\alpha)=1/2$ as the primary test and $1/4,2/3$ as variants. Try finite-rank mixed inputs and different divisions of the purifying system. Test the balanced case independently. Compare thermal analytic entropies to direct beam splitter preparations and partial traces, with at least one non-Gaussian phase mismatch. Refine the photon cutoff separately from input angles. Require $10^{-8}$ agreement for converged finite checks, retain high-energy failures and explain why exact silence alone is not a finite certificate. Give a finite readout to reject a representative extra hypothesis.

## Search log

~~~text
"phase conjugation" "factorization" quantum-limited phase conjugating channel decomposition intermediate channel divisibility extremal bosonic channel amplifier entanglement cost
"quantum-limited" "phase-conjugating" degradability factorizations input environment dilation conjugate amplifier channels minimal energy
"quantum-limited amplifier" "entanglement cost" complementary channel capacity minimum entropy exchange preparation purification thermal marginal Koashi Winter
"thermal" "phase conjugation" beamsplitter vacuum output certification source entanglement thermal marginal secret reference conditional entropy extremal
entanglement of purification separable splits "thermal" state vacuum "beam splitter" two mode Gaussian entanglement purification canonical purification Gaussian solution
"entanglement of purification" gaussian state "beam splitter" thermal modes common classical correlation minimal purification separable measurements quantum discord
"minimum output entropy" "complementary" amplifier thermal source entanglement of purification channel quantum correlations transmitted bosonic Gaussian channel reference
"entanglement of purification" "quantum-limited" amplifier Gaussian split thermal vacuum passive two mode optical state squashed entanglement
"channel" "post-processing" bosonic Gaussian channel phase conjugate lower bound minimum information loss entropy rigidity recovery complementary channel noisy
site:arxiv.org "entanglement of purification" "Gaussian" two mode purification separable thermal channel entanglement cost broadcasting squeezing
"entanglement of purification" "symmetric extension" coherent information entropy lower bound support symmetric subspace antisymmetric subspace Christandl Winter entanglement
"entanglement of purification" "symmetric subspace" theorem support entropy equals local entropy channel additivity bosonic states degradable
"entanglement of purification" "degradable" channel state entropy additivity supported on subspace degradable optimal determination rank
"entanglement of purification" "beam splitter" "thermal state" symmetric Gaussian vacuum support local entropy general purification EoP known
site:arxiv.org "entanglement of purification" "symmetric" subspace states quantum channel Antisymmetric state smaller marginal lower bound
"entanglement of purification" "generalized" symmetric degradable quantum channels supported subspaces maximally correlated equality local entropy
"Petz recovery map" "pure-loss" thermal reference attenuator amplifier quantum limited Gaussian channel exact expression gain inverse entropy contraction bosonic
"strong data processing inequality" "attenuator" thermal fixed state entangled side information entropy contraction beam splitter Gaussian references quantum entropies
"conditional entropy power inequality" beam splitter De Palma Trevisan attenuation bound thermal environment memory coherent thermal state contraction quantum strong data processing
"uniqueness" optimal purification "entanglement of purification" symmetric subspace thermal state lossy bosonic channel exact entropy Gaussian optimizer extremizer
"entanglement of purification" "antisymmetric" "symmetric" Christandl Winter totally symmetric support local entropy Chen
"entanglement of purification" "symmetric subspace" Harrow symmetric states entanglement cost Terhal Winter entropy subspace arxiv
"entanglement of purification" "symmetric" support antisymmetric Christandl Winter local entropy entropy purification bound degradable modern
"entanglement of purification" quantum state "degradable" "subspace" maximum local entropy strong subadditivity sufficient conditions
"weak monotonicity" "entanglement of purification" symmetric antisymmetric states lower bound monotonicity data processing
"On the Petz recovery map" thermal attenuator gain pure loss bosonic thermal petz relative entropy theorem formula
"Gaussian" Petz recovery map pure loss channel with thermal reference exact amplifier bosonic Wilde Lami Petz gain
site:arxiv.org pure loss Petz map thermal state Petz-Lite theorem number loss bosonic amplifier
site:arxiv.org "Petz recovery" "thermal attenuator" Gaussian Wilde Lami amplifier decrease relative entropy Bosonic
"entanglement of purification" "symmetric subspace" Christandl state symmetric rank subspace quantum entropy Renyi strong superadditivity entropy holography
"universal recovery" separable Hilbert space "theorem" Junge Sutter Renner Wilde recovery relative entropy Petz
site:arxiv.org "universal recovery" infinite-dimensional separable Hilbert spaces relative entropy recoverability Theorem Petz map modular
"Contraction coefficients" bosonic pure loss thermal attenuator relative entropy sharp quantum conditional SDPI Gaussian channel bosonic EPI
"Gaussian channels" complete strong data processing relative entropy Ornstein Uhlenbeck thermal bosonic logarithmic Sobolev infinite relative entropy quantum memory
"equality" bosonic pure loss relative entropy fixed point recovery information preserving code attenuator thermal state coherent data processing
"entanglement of purification" Gaussian "mixed states" geodesics holography auxiliary systems symmetric support optimal thermal beamsplitter
site:arxiv.org entanglement purification gaussian minimal extension entropy of purification holographic states non-Gaussian optimisation symmetric entropy
site:arxiv.org boson "pure-loss" "strong data processing" entropy contraction thermal fixed point beamsplitter quantum memories
"thermal" "attenuator" number "recovery" Petz map amplifier Gaussian relative entropy pure loss channel "strong" data processing inequality thermal memory oscillator
"quantum limited attenuator" "Petz" thermal reference quantum channel Gaussian amplifier inverse Fock coefficients mean thermal Petz channel
"pure-loss" "zero-error" bosonic channel attenuator zero error classical capacity injective complementary invertibility orthogonal outputs
"strictly contractive" pure loss optical attenuator orthogonal quantum states zero error fidelity amplitude damping bosonic injectivity attenuators
"zero-error" "Gaussian channels" Shirokov classical capacity orthogonal states Bosonic gaussian channel kernel injective
"pure loss" "zero-error" nonorthogonal bosonic attenuator channel classical zero error Shirokov noise quantum memory
site:arxiv.org "universal recovery" Junge Renner Sutter Wilde precise bound Theorem separable sufficiency
site:arxiv.org "Entanglement of purification" holographic conjecture Takayanagi Umemoto cross section definition inequality
site:arxiv.org "entanglement of purification" entanglement cost Terhal Horodecki Leung DiVincenzo Lemma symmetric local operations
site:arxiv.org "quantum channels" "strictly" contractive "orthogonal" loss bosonic attenuator gaussian subchannels Shirokov reversibility
site:arxiv.org "entanglement of purification" Renyi 2 unbalanced symmetry support thermal state bosonic splitting
site:arxiv.org "recoverability" extra systems Markov thermal attenuation loss channel entropy exchange purification rigidity
~~~
