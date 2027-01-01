# 74O · Can any fixed local quantum measurement reproduce the pair of deposits?

1 January 2027 UTC · [Source 2452cb48](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/2452cb4891817ed35152eaa02784786f2b1f472f) · [Plan](../RESEARCH_PLAN.md)

## Small claim and credit

Remove steering from [74N](gaincurve.md). Feed a fixed local meter a normalized ray with first population $p$, or a finite number of copies, with no correlated program telling it $p$. Compare the full record in total variation, its convolution with independent additive noise and a single two-bin event. Seek the best possible approximation for the exact record, an explicit separation at finite resolution and a successful imitation of the two-bin rates if the resources change.

* [McLaren, Plosker and Ramsey, §2, paragraph before Definition 2.3](https://arxiv.org/pdf/1801.00331#page=4), [publication record](https://roam.macewan.ca/items/9eb196bf-7f94-4b95-ae16-b006d5c6cc7b), give a single dominating measure for a fixed POVM via any faithful density operator on separable space. No bounded operator density is required. [64W](paymentclock.md) already exploits common domination for a clock. [Watrous, Thm. 3.4](https://cs.uwaterloo.ca/~watrous/TQI/TQI.3.pdf#page=5) gives the two-state optimal testing bound. These results are prior. The extra step is that the analytic surface in 74N has regular pieces whose constant-gain slices are disjoint within each piece.
* [Brun, Eq. (1) and §II](https://arxiv.org/pdf/quant-ph/0401067#page=3), Quantum Information and Computation 4, 401 (2004), gives polynomial expectations on copies. [Experimental Quantum Bernoulli Factories, Eq. (5)](https://arxiv.org/pdf/2602.06193#page=3), [published article](https://doi.org/10.1063/5.0335817), explicitly obtains $2p(1-p)$ using two identical qubits in the family there. We need a *whole law*, positivity, arbitrary input phase, a hidden swap and a fixed copy budget. Averaging over the phase gives ordinary binomial coefficients. No originality claim for this mechanism.
* [Support and distribution inference from noisy data, §2.2](https://arxiv.org/pdf/2304.09452#page=4), preprint inspected, concerns a more difficult identifiability problem with unknown noise. Here the same noise law blurs each compact signal law. Division near the origin and analytic continuation are sufficient. Screened POVM domination, measurement comparison, state discrimination, deconvolution, Bernoulli factories and subsequent experiments. Selected publications, preprints and index entries only.

## Fix comparison before computation

For full records, fix any positive finite duration and all interior gains. Seek a worst-case total variation theorem using the regular charts, then test whether arbitrary fixed additive blur can give exact agreement for any fixed finite number of copies. Include a control that deletes all dependence by reporting a constant. Distinguish independent blur, coarsening, infinite precision and approximate agreement. No numerical result may establish a measure-zero claim.

For the one-bit comparison use 74N's duration 32, .70 and .02, fresh fair hidden swap of the occupations and common random phase for all copies on each launch. No correlated side channel. Keep all records. Fit one outcome only, both fractions at least .20. Use the certified .01 meter and .02 replacement allowances. For 1–6 copies compare the optimal gap by a direct tensor calculation, count statistics and a linear program minimizing the worst error in the **two** nominal rates. Test the first successful fit, if any, on .17 and .50 with no refit. Phase and swap are hidden from the receiver. Check a revealed label as a broken control. Use at least $k+1$ equally spaced phases for $k$ copies. Tolerance $10^{-8}$ on analytic comparisons. Use the 1,024-node numbers in [74N](gaincurve-data.csv) as nominal targets only. Preserve failures.

One prospective test here of the two-copy limit versus the guarded lower gap. Require one-sided .001 Hoeffding error for each direction, midpoint cut, independent launches. Include a smaller design, 20,000 synthetic experiments, seed 74015. Check a common Gaussian read error on a fixed higher-resolution grid and preserve the large-blur failure of threshold sensitivity. Report the effect of any unbudgeted preparation leak.

## Search log

~~~text
"POVM" "dominated" scalar measure full rank faithful state separable Hilbert space measure Naimark absolute continuity arxiv
positive operator valued measure separable Hilbert space admits dominating probability measure trace class faithful state Radon Nikodym Holevo arxiv
"quantum statistics" positive operator measures all distributions dominated fixed measurement separability trace norm probability total variation measurement uncountably many singular
"mutually singular" "POVM" nonorthogonal quantum states separable distinguishability measurement outcome probability distributions arbitrary
quantum measurements simulate nonlinear functions of quantum state k copies polynomial expectation Bernstein approximation exact postprocessing Brun quantum program arXiv
"quantum Bernoulli factory" "Bernstein" fixed number copies transformation polynomials probability phase averaging qubits q sampling
"programmable" quantum measurement discrimination orthogonality Nielsen measurement outcome distributions exact approximation state estimation qubit phase randomized
"Le Cam" "quantum" statistical comparison experiments deficiency simulation measurement minimax total variation approximate classical statistical experiment
"single copy" "state function" deterministic nonlinear state measurement no go theorem pure nonorthogonal distinguish probability no signaling POVM discrimination
"POVM" "faithful state" absolute continuity scalar measure trace full rank measurement Holevo positive operator-valued measure Radon arxiv
"POVM" "absolutely continuous" full rank induced probability measure quantum state positive operator valued infinite measures arxiv Plosker
"every POVM" outcome distributions dominated "control measure" separable Hilbert trace faithful operator valued probability quantum measurement
"Bernstein" "quantum" coin probability arxiv measurement diagonal n copies unknown phase state estimation twirling symmetric subspace
"Bernstein polynomials" "quantum" swapping expectation polynomial functions quantum state n copies occupation numbers measurement POVM
no cloning quantum Bernoulli factory exact probability functions polynomials number of coin flips n copies phase arxiv
injection convolution additive errors nonparametric deconvolution zeros characteristic functions compact support near origin identifiability multivariate probability measures analytic Fourier theorem
total variation deficiency Le Cam experiments simulation quantum measurement classical statistical comparison randomization theorem Jencova arxiv
site:arxiv.org plosker ramsey McLaren "full-rank" operator valued measures integration mutual absolute continuity quantum measure trace
site:arxiv.org "full-rank" density operator POVM induced scalar measure trace absolutely continuous "POVM" separable McLaren
site:arxiv.org "Bernstein" "Quantum" "Bernoulli" probability polynomial copies amplitude phase measurements exact Nacu Peres
site:arxiv.org "state estimation" "binomial" phase-covariant qubits unknown phase identical copies dicke state probability fidelity
site:arxiv.org "quantum Bernoulli factory" producing probability classical random coin qubit single variable quantum randomness transformation Dale
site:arxiv.org identifiability deconvolution noise known characteristic function nonvanishing near origin compact support probability distribution analytical density Gassiat
site:arxiv.org relative approximation simulation continuous variables quantum state measurement total variation singular probability unbiased distributions unknown state self tomography copies
"McLaren" "Plosker" "Ramsey" On Operator Valued Measures Jamiołkowski Radon Nikodym theorem full rank POVM quantum random variables arXiv 2019
site:arxiv.org operator valued measures "quantum random variables" "full-rank" Radon Nikodym existence relative to any full rank density operator POVM Plosker McLaren
"quantum" "Bernoulli factory" classical probability function keane nacu "Bernstein polynomials" fixed number coin tosses 2005
"Dicke" "binomial" q copies "phase averaging" quantum phase photon states symmetric qubits random phase averaging decoherence arxiv
"Quantum hypothesis testing" Helstrom discrimination commuting states rank orthogonal supports trace distance arxiv theorem measurement maximum
"deconvolution" "characteristic function" compactly supported convolution injective independent noise Paley-Wiener Fourier transform probability measures signals known noise
"On Operator Valued Measures" McLaren Plosker Ramsey doi 2020
"holevo-helstrom theorem" Watrous theorem 3.4 two states distinguish trace norm
"experimental quantum Bernoulli factories" "Bell-basis" probabilities measurement arxiv measurement f(p)
"Support and distribution inference from noisy data" publication DOI
~~~
