# 27T · Can a single reference justify the angle bound?

28 December 2026 UTC · [Source 473b54a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/473b54a659eefbaaf3830a2dbc35841eb651de70) · [Question from 27S](fringe-proof.md) · [Prior reference calibration](../Fields/steering-proof.md)

## Smallest claim

Let a two-level reference tag two wave vectors $u,v$. Supply the pure-reference probabilities on the path and sum/difference axes only. An unknown meter has a fixed law for each pure input. Use a different, auxiliary measurement on the wave to prepare two known pure states on the reference. Can one such auxiliary basis, chosen for each pair, force **both** reference marginal means independently of the unknown auxiliary frequencies? If so, check whether conditional preparation in the opposite direction and the two marginal equalities already imply the general measurement rule, bypassing a separate angular assumption. Identify all extra assumptions. Contrast a test involving just one pair with a law on the entire mode.

## Nearest prior results

* [Cavendish, 2026 preprint, Theorem 1, §§4.3 and 6, Postulates SMQC and PL](https://arxiv.org/pdf/2610.22823#page=25) gives the central no-signalling to POVM implication. SMQC includes the squared marginal weights and conditional mixture law for the qubit experiment. The parallelogram step is prior work. Here the unknown step is whether the weights can be inferred using a second choice on the system side, leaving conditional **rays**, identity of response and a pure-reference calibration as explicit assumptions. [Nenashev, 2013 preprint, Assumption 5, Eq. (5)](https://arxiv.org/pdf/1308.5384#page=4) uses conditional spin states and additional dynamical assumptions. [Nashev (2016), opening statement and the density-matrix argument](https://arxiv.org/abs/1601.08205) and [Nenashev (2014)](https://arxiv.org/abs/1402.2919) address the operational derivation of measurement effects. [Han and Choi, Eq. (1)](https://arxiv.org/pdf/1307.2026#page=2) impose consistency of the two measurement orders, stronger than equal unconditioned marginals.
* [Torres Alegre, Theorem 1 on probability deformations](https://arxiv.org/pdf/2512.12636#page=8) and [infinite-dimensional version, Theorem 1](https://arxiv.org/pdf/2602.09056#page=9), preprints, use a steering structure. The former deformation includes a complement constraint. Our broken event response need only specify one event and assign its complement the remaining probability. [HJW, 1993](https://doi.org/10.1016/0375-9601(93)90880-9) is the established general construction of ensembles. [26S](../Fields/square-proof.md) and [26T](../Fields/steering-proof.md) in this repository infer probabilities on a qubit from a rotational family plus steering premises. Applying those assumptions on **every** two-plane is an alternative to a trusted qubit.
* The matrix problem is prior. Two traceless Hermitian matrices are the real and imaginary parts of one traceless matrix. Apply unitary zero-diagonal reduction. [Damm and Faßbender, SIAM J. Matrix Anal. Appl. (2020), §2.4 Proposition 2.13(b)](https://doi.org/10.1137/19M1294265), as stated in [Tran, 2026 preprint, Theorem 2.4(i,ii)](https://arxiv.org/pdf/2609.20161#page=6), cover this and the third-matrix obstruction. [Yang, Imai and Pezzè, preprint, Theorem 1](https://arxiv.org/pdf/2601.21801#page=2) use simultaneous zero diagonals in quantum metrology. Here the traceless matrices must encode the **normalized conditional means**. A mere equality of the unnormalized differences would leave dependence on the unknown weights.
* Searches included remote state preparation, steering with unknown weights, generalized measurements, qubit derivations, earlier and later no-signalling arguments, expectation-preserving decompositions, matrix diagonal constraints and power-law deviations. The reduction is likely a combination of established results. Its purpose is to audit where the probability inputs are used. I did not locate a statement of this exact auxiliary calibration protocol and make no priority claim. Some comparisons rely on abstracts and preprint versions. The proposition number in the SIAM article is taken from Tran's attribution.

## Frozen comparisons

1. A pure reference specified by two complex components has two independently calibrated binary responses. The unknown wave meter uses the same law whether a ray is directly prepared or conditioned on the reference. In the auxiliary setting require conditional agreement in the reverse direction. Settings at one side cannot affect the other marginal. Assume full binary identification in the ideal derivation. Handle zero and parallel vectors separately. Compare the two-axis result to all three axes and to a purely real auxiliary basis. Try dropping either directional premise. Derive only the weakest effect statement that follows. Check whether 27R then fixes the ideal coordinate meter without separately assuming 27Q or the disk of 27S.
2. Check arbitrary complex sources with seed 272000, at least 200 independent Gaussian coefficient matrices plus fixed diagonal, real, nearly product and rank-one controls. Construct the auxiliary basis by a real vector perpendicular to two coefficients. Check it independently by solving the two diagonal conditions or from the two pure Bloch vectors with the desired coordinates. Test a common basis for all three and a restricted real basis. Absolute $10^{-9}$ tolerance for identified conditional means on well-conditioned cases. Report tiny branch norms and conditioning separately. Changing auxiliary weights to zero or one must leave the two inferred means unchanged.
3. Broken response to the first wave coordinate is the fourth power of its normalized modulus. Test $\sqrt p\,|00\rangle+\sqrt{1-p}\,|11\rangle$, $p=0.70$ primary, $0,0.25,0.50,0.95,1$ held out. Optimize the free path weight against the two unconditional discrepancies and compare with a separate linear program. Compare the ordinary quadratic rule. Hide some auxiliary tags to find the loss of a robust inference. Test a mismatched conditional law as a no-signalling control.
4. Simulate all four combinations of two binary choices per side, 100,000 launches per combination with a nested half-sample check, seed 272001. Include a 2% independent loss control on both sides with explicit failure cells. Primary endpoint is the larger of two directed marginal differences. Use one-sided simultaneous size 1% over the two differences, 95% power against the best compromise in the specified fourth-power example and a 0.005 adverse tolerance per difference under either hypothesis. No conditioning away losses. Compare the assumptions and control count with both standard theory and the original temporal hypothesis.

## Search log

~~~text
m3358  Born rule derivation joint qubit ancilla two-dimensional trusted reference state remote conditional preparations no-signaling no signalling isolate all measurements by steering arbitrary input overlap
m3359  "Born rule" qubit reference ancilla only arbitrary measurements derived probability "no-signaling" superposition ancillary two dimensional state
m3360  "Born rule" ancilla "steering" arbitrary measurement probabilities positive effects Bob one qubit pure state preparations mixtures non-signalling Masanes Galley Mueller
m3361  derive POVM effects from no signalling "qubit" ancilla projective states Gleason Born probability minimum number reference measurements using superpositions
m3362  "Born rule" derive individual measurement operator no signalling controlled superpositions conditional states norm squared law qubit pure states no postulate 2026
m3363  no signalling nonlinear modifications quantum mechanics derive Born rule distribution measurement postulate remote ensembles qubit decomposition arbitrary Hilbert space Cavendish 2026 subsequent
m3364  "Born rule" derive quantum measurement "Cavendish" "steering" probability 2026 new reply
m3365  "Born rule" projective geometric derivation qubit no signalling microscopic conditional repeatability POVM Schrödinger HJW arbitrary dimension assumptions known Born rule apparatus
m3366  "Born rule" "no-signalling" steering no mixture probability "qubit" state remote arbitrary probability all Hilbert spaces cubic 2026 rotation symmetry
m3367  quantum unknown measurements Born rule derive POVM for infinite dimensional system via qubit probes finite span compatibility positive expectation quadratic forms
m3368  derive probability from affine Born qubit measurement restrictions to every 2 dimensional subspace complex Hilbert space Gleason two-dimensional subspaces polarization proof
m3369  "Born rule" "two-dimensional subspaces" qubit probability polarization identity frame functions every pair subspace density operator effects quantum measurement
m3370  "frame functions" "two dimensional subspaces" Born Gleason qubit arbitrary POVM frame probabilities restrictions density operator lemma quadratic form Jordan von Neumann
m3371  "Born rule" "Jordan-von Neumann" parallelogram steering ensembles derivation arbitrary dimensional positive operator geometry no signaling probabilities
m3372  "number of measurement outcomes" universal qubit trusted reference conditional quantum states informational completeness steering POVM reconstruction HJW Hughston Jozsa Wootters
m3373  remote state preparation arbitrary qubit ensemble no signalling proof Born rule from Schmidt steering qubit EPR pair state postulate probabilities no Born entanglement
m3374  qubit "post-measurement" "Born rule" no signalling remote preparation norms zero branch complementarity overlaps derive probabilities generalized instruments 2026
m3375  "simultaneous hollowization" two traceless hermitian matrices orthonormal basis both zero diagonal quantum information quantum measurement no signaling
m3376  "simultaneous" zero diagonal two traceless Hermitian matrices completely entangled subspace qubit decomposition common unbiased basis two observables theorem
m3377  quantum decomposition pure states same two expectations equal conditional probabilities theorem Schrodinger unbiased ensembles two observables total variance conditions
m3378  density matrix pure state decompositions with equal expectation values of two observables quantum phase estimation Poincare no signalling unbiased ensembles known results
m3379  qubit any mixed state decompose two pure equal expectation values two observables decomposition Bloch steering unbiased pure states "Born rule" no signaling
m3380  "two observables" mixed quantum state decomposed pure states same expectation values Toth Petz convex roof Yu equal variance ensembles
m3381  "unbiased decompositions" expectation values equal quantum mixed state orthogonal ancilla projection two pure same expectation values reconstruct no signalling probability
m3382  quantum "Born rule" "unbiased" remote prepared states ensemble fixed probability all components no-signaling mixed states qubit decomposition derivation invariance basis quantum measurement
m3383  "Born rule" quantum probabilities from local pure state statistics steering equal branch weights "no signalling" conditional probability bipartite pure states biased
m3384  quantum steering no-signaling arbitrary measurement derived from steering trusted qubit known relative state "Born rule" remote preparation projective weights general dimension
m3385  "qubit" "steering" reconstruct quantum measurement from no signalling entangled probes positivity probabilities probability black box measurement postulates POVM Fedida Kent Cavendish
m3386  "quantum probability" no signalling "Born rule" operational assumptions no remote outcome probability Shafiee Gisin Ziman conditional measurements physical inference
m3387  qubit "Born rule" no-signalling geometry entangled ancillary qubit statistics general measurements derivation uniform ensemble quantum mechanics 2026
m3388  "Born rule" polarisation identity Gleason superpositions two-level subspaces POVM qubit frame functions probabilities rotation orbit positivity Generalized Gleason theorem
m3389  "Simultaneous Hollowization" theorem zero diagonal Damm Faßbender two hermitian arxiv corollary
m3390  "Simultaneous Hollowization" quantum measurements traceless Hermitian observables multiparameter estimation two SLD zeros commuting density expectation
m3391  "two" "expectation values" mixed states decompositions same expectation two observables convex geometry quantum information roof two Hamiltonians mixed states Weis
m3392  "Born rule" derive qubit Nenashev black box measurement assumptions no-signalling 2014 2016 reduced density Born Cavendish critique 2026
m3393  "marginal probabilities" "Born rule" entangled Schmidt equiprobable phase no signaling pure states conditional ensembles two levels p_a p_b
m3394  "standard marginal" "Cavendish" POVM measurement postulates Born reference measurement no-signalling linearity
m3395  "unbiased decomposition" quantum states density matrix joint numerical ranges expectation values ensembles equal variance observables paper Fillmore Horn Zyczkowski
m3396  "Born rule" "steering" no signaling qubit marginal probabilities pure conditional amplitudes joint measurement probability Masanes Busch Gleason steering category
m3397  "Born rule" "quantum probability assignment limited by relativistic causality" qubit probability entangled bipartite pure states critique Han Choi Gisin arxiv proof
m3398  two quantum states common preparation ensemble decompositions equally likely conditional pure states probabilities commuting observables qubit density matrix Erasure Wiseman steering
m3399  "On the relationship between the POVM" Cavendish full "SMQC" assumptions paper preprint projective
m3400  "POVM" "Born rule" measurement linear assumptions no signalling black box Neumaier Nenashev Hance Kent 2026 deriving probability all effects operational equivalence quantum
m3401  "Simultaneous Hollowization, Joint Numerical Range" site:arxiv.org Damm lemma traceless
m3402  "simultaneously hollow" hermitian matrices pair zero diagonal "Damm" theorem Proposition 13 eigenvector orthogonal quantum
m3403  "Born rule" deviations squared probabilities four power "no signalling" two qubit steering no signaling test 70 30 fourth power
m3404  "Born rule" generalization no signalling "steering" unequal outcomes powers deviation p squared signalling inequality optimized no signaling Gisin Polchinski steering
m3405  "Born rule" square "no-signalling" gisin 4th power quantum probabilities two qubit no signaling tests modified nonlinear response violation
m3406  "no-signalling" derive probability amplitude Schmidt bases entanglement "Born rule" equal conditional states measurements joint probability calibration marginal note 2026
m3407  quadratic functions on Hilbert spaces "parallelogram law" no signaling measurement rule operational Gleason's theorem universal measurements POVM Cavendish Nenashev
m3408  "Born rule" "no signal" two qubits conditional pure state "no signalling" Thm arbitrary local marginals Gisin Mach Zehnder verification bipartite
m3409  single qubit multiplicative rule Born weak assumptions derivation arbitrary measurements Grothendieck conditional preparation quantum reference known calibrated projective Nenashev measurement black box
m3410  "Simultaneous Hollowization" Damm Faßbender preprint pdf two hermitian "Proposition" simultaneous unitary transformation hermitian
~~~
