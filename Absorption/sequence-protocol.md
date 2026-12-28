# 30B · A train of pulses, one finite clock

28 December 2026 UTC · [Source ec3cf17](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ec3cf17dc290ba0e11f8fbcae045ab94af796a7c) · [Single absorption](deposit-proof.md)

## Prior work and scope

Can a receiver read an entire string of independent time signs while paying a prescribed meter on each pulse? Only the clock may store energy between events. Compare instantaneous payments and reports with a collective reader that settles all meters at the end. Count whole strings per preparation of the clock. Allow arbitrary degenerate memory, no feedback from the sign key and no power supply. First use either the low or high energy of each excitation as the sharp payment. Vary the order, keeping total cost fixed.

* [Bartlett, Rudolph, Spekkens and Turner, NJP 2009](https://doi.org/10.1088/1367-2630/11/6/063013), [Eqs. (47), (59)](https://arxiv.org/abs/0812.5040), give perfect decoding on full irreducible sectors with a uniform token. Counting full charge sectors already gives a candidate success probability for a string. [Eldar, IEEE TIT 2003](https://doi.org/10.1109/TIT.2002.807291), [Theorem 4](https://arxiv.org/abs/quant-ph/0206093), gives the unambiguous optimum for linearly independent geometrically uniform states. [Eldar and Forney, IEEE TIT 2001, Theorem 4](https://arxiv.org/abs/quant-ph/0005132) gives the minimum-error square-root measurement for the abelian orbit. These apply to individual total energies. Use them as prior results.
* [Bartlett et al., NJP 2006](https://doi.org/10.1088/1367-2630/8/4/058), [§IV, Eqs. (19)–(20)](https://arxiv.org/abs/quant-ph/0602069), give phase reference shifts, an averaged update and reference longevity. [Åberg, PRL 2014](https://doi.org/10.1103/PhysRevLett.113.150402), [supplement Propositions 3–4](https://arxiv.org/abs/1304.1060), concerns reuse. [Vaccaro, Croke and Barnett, JPA 2018](https://doi.org/10.1088/1751-8121/aac112), [Eqs. (20)–(22)](https://arxiv.org/abs/1804.05154), already calculate entire strings through products of shifts. Their shifts commute in that calculation. Test the effect of both hard energy boundaries and finality of earlier payments.
* [Chiribella, Yang and Renner, PRX 2021](https://doi.org/10.1103/PhysRevX.11.021014), [reversible gate task](https://arxiv.org/abs/1908.10884), and [Ahmadi et al. §III](https://arxiv.org/abs/1209.0921) provide neighboring resource and measurement comparisons. An accuracy guarantee for a reusable gate or a marginal channel does not specify whole-string success with final meters.

Searched forward by names, titles, conservation laws, finite tokens, coding, unambiguous discrimination, repeated use and block decoding. Checked original text for the main comparisons above. Later indexing includes irrelevant hits and abstracts or rewritten snippets. No priority conclusion. Investigate only the residual constraint of final payments, the width bound and attainability.

## Before testing

* Uniform independent signs, gap units, initial clock ladder 0 through N. Compare correct complete strings allowing errors, and unambiguous complete strings with blanks. Include all failures. The driven quantum decoder can achieve unity. The closed quantum prediction must include correlations. A linear classical mixer reproduces normalized amplitudes without specifying a discrete history. Treat independent multiplication of the best fresh-clock score as a hypothesis to break.
* Test N = 1, 2, 3, 5 and hold out 0, 4, 7. Compare fixed, grouped and alternating payments and enumerate orders through length 6. Use an explicit signal and pointer evolution and an independent calculation by energy sector or path enumeration. Compare uniform, nonuniform and optimized clocks. Check missing clock coherence, a replenished clock and repeated identical signs. Require agreement to $10^{-9}$ in probabilities, normalization and analytical limits. Include a string longer than the clock span.
* One proposed rejection, N = 1, four pulses with payments low, low, high, high. Count a correct whole string and all four valid deposits and empty signals. Compare the upper bound for immediate readout against a block reader. Independent fresh clocks across blocks only. Use .003 adverse allowance, one upper binomial tail of size .01 and target power .95. Withdraw if there is no gap above calibration. All other comparisons are descriptive.

## Search ledger


~~~text
m5201  unambiguous discrimination reference frames multi qubits σx energy bounded battery reuse multiple relative phase signs quantum discrimination maximum success probability finite reference charge conservation
m5202  quantum reference frame degradation distinguish sequence qubits plus minus independent jointly optimal state discrimination longevity Wigner Araki Yanase reuse finite clock
m5203  superselection finite phase reference decoding many qubits U(1) transmission reference frame unambiguous transmission multiple bits phase encoding Bartlett Rudolph unconstrained quantum channel
m5204  quantum bounded phase references coherent discrimination multiple strings binary signs reusable quantum clock shifts convolution success probability covariant operations conservation laws
m5205  minimum error distinguish all bit strings states Hadamard measurement under energy conservation quantum resource theory coherence multiparticle WAY theorem repeated
m5206  sequential maximum likelihood reference frame repeated use energy conservation absorbing photon charge shift fixed work quantum battery energy measurement qubit longest run coherent phase reference
m5207  multiple uses finite phase reference cumulative errors reference degradation optimum measurements half-infinite coherence source ref quantum optics photodetection quantum number
m5208  'Degradation of a quantum reference frame' optimal adaptive sequence phase reference relative measurement Bartlett equation finite phase relative qubit
m5209  Chiribella Yang tradeoff quantum clock cloning measurement conversion multisignal energy fidelity success binomial quantum clock energy coherent reference many uses
m5210  'Quantum measurement of coherence' unambiguous finite battery optimal discrimination reference energy constraint probability binary repeated WAY 2025 2026
m5211  pure U(1) frameness probabilistic conversion maximum probability k copies qubit coherent states finite uniform clock concentration Gour Spekkens superselection number distribution
m5212  block state discrimination phase superselection references unambiguous linear independence Hadamard basis group covariance geometrically uniform pure states optimal success Eldar reciprocal
m5213  collective measurement phase reference charge conservation energy preserving diamond norm implementing gate Hadamard quantum register quantum battery decoding words
m5214  quantum coherence catalytic coherence many operations exact success reuse two element POVM ledgers uniform reservoir finite shift chance errors coherences
m5215  convolution matrix optimal finite reference battery energy cost quantum computation many qubit Hadamard overlaps binomial coefficients phase gate charge conservation
m5216  superselection rules quantum communication optimal coding qubits independent bits synchronize phase finite RF comparison De Vicente
m5217  quantum information conservation charge optimal unambiguous discrimination group covariant unitary discrimination finite clock sequential reuse projective measurement
m5218  'unambiguous' phase reference number superselection many quantum systems binary discrimination discrete abelian group Fourier success probability Chefles Eldar geometrically uniform
m5219  'degradation of a quantum reference frame' phase lifetime optimal repeated state discrimination finite reference qubits adaptive phase 2025 2026 coherence Bartlett bounded measurement
m5220  'unambiguous discrimination' 'geometrically uniform' quantum states Hadamard optimal probability smallest Gram eigenvalue reciprocal group two design 2025
m5221  Bartlett Rudolph phase reference reusing quantum states multiple optimally decoding finite U(1) block phase information transmission missing reference streams lower bounds
m5222  error-free measurements of complementary basis conservation sequential repeated WAY constraints phase clock projective reference consumption 2024 2025 2026
m5223  'catalytic coherence' correlations repeated use finite energy hidden correlations probability all successes coherence reservoir uniform Åberg Vaccaro
m5224  optimal discrimination quantum reference frames weak and strong symmetries measurement longevity reuse exact phase quantum multi qubit measurements probability none errors discrimination
m5225  quantum communication under U(1) phase reference frame superselection group sign decoding message probability all strings correct bounded token pretty good measurement discrimination symmetric states
m5226  'Optimal Detection of Symmetric Mixed Quantum States' abelian geometrically uniform pure quantum states square-root measurement Eldar Forney 2001 minimum error
m5227  frameness finite reference measurement lifetime discriminating phase flip N qubit repeated use phase reference no refresh energy constraint exact unambiguous measurement 2026 phase catalysis
m5228  quantum reference frame longevity qubit frequency complementary basis measurement optimal reuse coherent measurements degradation thermal constraints error-free repeatability tradeoff 2025 2026
~~~
