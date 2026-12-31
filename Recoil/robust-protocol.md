# 28G · A three-register test without exact symmetry promises

28 December 2026 UTC · [Source 58f4594](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/58f45946b374000b357364c90c27cc367a9ad422) · [Ideal example](train.md) · [Current plan](../RESEARCH_PLAN.md)

**Claim before calculation.** For the earlier fixed three pulses, can one calibrated joint instrument rule out *any* mixture of states product across one of the three cuts? No assumption of permutation symmetry, purity, identical ports or a shared direction in the null. Keep every launch. Test an overlap measurement, the previous analyzer, and a linear witness allowing coherent mixing within fixed total transfer, with a preference for simple integer weights. A numerical optimizer is a design tool. The rejection bound must be independently certified.

## Closest results and limits of the search

* [Jungnitsch, Moroder and Gühne](https://doi.org/10.1103/PhysRevLett.106.190502), PRL 2011, [Eqs. (2)–(4)](https://arxiv.org/abs/1010.6049), gives the fully decomposable witness criterion, optimizing a common operator with one positive-matrix decomposition for each bipartition. This is the principal method, established prior work. We can constrain accessible operators and spectral range in place of fixing the trace. Inconclusive searches do not generally imply biseparability.
* [Miklin et al.](https://doi.org/10.1103/PhysRevA.93.020104), PRA 2016, [Eqs. (3)–(5)](https://arxiv.org/abs/1506.05766), and [Mićuda et al.](https://doi.org/10.1364/OPTICA.6.000896), Optica 2019, [Eqs. (2)–(6)](https://arxiv.org/abs/2008.01599) address mixtures with separable pairs and an experiment with two-body witnesses on qubits. Their states and available observables differ. Testing the whole using only pair data is a distinct restriction. [Caspar et al.](https://doi.org/10.22331/q-2022-03-22-671), Quantum 2022, [Eqs. (1)–(6)](https://arxiv.org/abs/2104.08216), study path entanglement with local optical measurements. Our readout may be a joint basis change on the retained registers.
* The [exact symmetry lemma used in 28E](train-protocol.md) is insufficient for noise. [Chen et al.](https://doi.org/10.1103/PhysRevA.94.042333), PRA 2016, [Observations 1–2](https://arxiv.org/abs/1603.03245) discuss stability and give Dicke overlap bounds. [Novo, Moroder and Gühne](https://doi.org/10.1103/PhysRevA.88.012305), PRA 2013, [Observation 3](https://arxiv.org/abs/1302.4100) proves an equivalence for fully permutation-invariant three-qubit states. Our readout concerns three three-level registers, with unrestricted asymmetries.
* [Skwara et al.](https://doi.org/10.1103/PhysRevA.76.012312), PRA 2007, [Eqs. (3)–(6)](https://arxiv.org/abs/quant-ph/0608058), addresses lost outcomes in witnesses. [Dirkse et al.](https://doi.org/10.1088/2058-9565/ab8d88), Quantum Science and Technology 2020, [Theorems 1–2](https://arxiv.org/abs/2002.12400), provides a broader statistical treatment with correlated errors. Use independent calibrated trials here and separate calibration failures from the unknown state.
* Followed references from the support and projection tests to positive partial transpose mixtures, subsequent experiments, low-setting tests and 2026 work. Open preprints used for equation locations, indexed literature and web searches without exhaustive citation coverage. No claim of priority. The remaining computation is a certificate for the particular ordered source registers and a check of what the measurement actually needs to resolve.

## Frozen design and checks

Use vacuum, two degenerate oscillator ports, coherent resonant [areas](train.md) $(6,15,5)\pi/8$, one excitation per fresh source, a stored three-level register of the source and column per passage. Interactions are off before the analyzer. The standard quantum model uses precisely the same state and readout, predicted by direct propagation and independently by integrating the common direction. A classical record of the times leaves a mixture of products. A classical simulator allowed an arbitrary joint response is outside this comparison. No experimental observations or new fundamental laws.

* Fix the state and geometry. Search observables preserving total transfers, with the same port convention at all times. Try the previous one-cut test, alignment with both desired coherent sectors, a pair-only search and a less restricted joint instrument. Choose one fixed score in $[-1,1]$ for independent future measurements. Prefer a low-complexity score retaining most of the best verified signal. Report unsuccessful restrictions and optimization issues. Test exact rational matrix certificates for all cuts, bound the spectral range and compare with full evolution to absolute $10^{-8}$. No reliance on semidefinite solver feasibility alone.
* Test phase drift, occupation dephasing, unequal links, isotropic noise and a broken time record. Hold out the earlier identical-pulse example, and the chirp and a different seed. Include explicit biseparable challenges with entangled pairs. Verify the whole output distribution on the main design. Reproduce the one-cut result before replacing its readout.
* One prospective comparison against biseparability. Nominal registration .92 per complete triple, sign flip .02 on registered scores, residual bounded absolute mean bias .010. Missing runs score zero. Give a second conservative calculation allowing arbitrary selection of losses. One-sided .01 size and .95 target power under stated calibrations. Compare with 28D and 28E on the same footing, including preparation cost. A failure to reject does not prove separability. A predicted effect too small for these error allowances is a negative experimental result.

## Queries

~~~text
m4054  "genuine multipartite entanglement" "symmetric subspace" approximate support imperfect symmetry lower bound fidelity leakage witness bipartite
m4055  "symmetric states" "genuine multipartite entanglement" robust entanglement witness approximate permutation symmetry leakage projection quantitative noisy symmetric subspace
m4056  "approximate symmetry" entanglement witness "symmetric subspace" biseparable entanglement depth collective spin projected
m4057  "genuine multipartite entanglement" "symmetric subspace" "robust" symmetric projection local filters negativity Augusiak quantitative theorem
m4058  genuine multipartite entanglement from bipartite entanglement witnesses projector on symmetric subspace quantitative bound confidence symmetry measurement
m4059  "biseparable" violations "antisymmetric" symmetric subspaces entanglement witness SWAP expectation robustness approximation
m4060  "entanglement" "almost symmetric" genuine multipartite entanglement tripartite near-symmetric states noisy bosonic Dicke subspace collective operators leakage
m4061  "approximat* symmetric" biseparable states symmetric fidelity entanglement witnesses restricted class symmetric groups
m4062  "multipartite entanglement" "permutation invariance" "biseparable" PPT mixtures symmetric qubits semidefinite programming symmetry three qubits
m4063  "witness" "fully decomposable" "PPT mixtures" multipartite entanglement genuine Jungnitsch Moroder qudits analytic witness algorithms
m4064  "Genuine Multipartite Entanglement Negativity" witness minimum operator norm multipartite correlations partial transpose biseparable discrimination SDP
m4065  "biseparability" NPT "multilevel" three qutrits measurement incomplete data dephasing W state mixture white noise temporal bins efficiency
m4066  "biseparable" multipartite "fully decomposable witness" "incomplete" data robust entanglement witness few measurements
m4067  genuine tripartite entanglement witness analytic W states mixture single and two excitation sectors vacuum double counts local filters phase coherence exchange operators
m4068  "genuine multipartite entanglement" "single photon" witness local projections W states higher dimensions loss phase randomization cavities multiphoton calibration
m4069  "genuine multipartite entanglement" "three qutrits" witness photon number conservation local reference frames collective SU(d) invariant states source pulse trains
m4070  "U⊗U⊗U" tripartite entanglement states with unitary symmetry local flags singlet and erasure states Werner states Eggeling Werner biseparable extreme points
m4071  "detection loophole" "entanglement witnesses" detectors no-click efficiency witness worst case outcome calibration trusted states
m4072  "entanglement witness" detection "bounded systematic errors" arbitrary correlated noise finite statistics non-iid quantum experiments
m4073  tripartite entanglement witness derived from three bipartite witnesses symmetric projection fully decomposable analytic semidefinite matrix element criteria conditional cuts 2026
m4074  "multipartite entanglement" "Dicke" "symmetry" witnesses robust observables 2026 2025 spin symmetric distinguishable bosons incomplete leakage
m4075  "genuine multipartite entanglement" fidelity bipartite witness approximate symmetric subspace entanglement depth leakage suppression 2026
m4076  "fully decomposable" multipartite entanglement "analytic" witness partial transpose GME mixtures of W and anti-W states rank support
m4077  multipartite entanglement "few" witness leakage conditional projection tripartite GME crosstalk phase-independent noise state coherent pulse train
m4078  genuine multipartite entanglement witness projection onto two-dimensional subspace W and anti W Dicke no correlation three qubit witness maximal overlap product vectors numerical weights
m4079  W anti-W states GHZ "projector" genuine tripartite entanglement witness no-correlation genuinely entangled subspaces mixture W arbitrary phases biseparability
m4080  tripartite entanglement witness via projected pair negativity spectator coherence conditioned two body W anti W PPT mixtures projected data randomized
m4081  "genuine multipartite entanglement" "W" "anti-W" state collective witness entanglement matrix elements weighted phases noisy mixture vacuum 2026
m4082  "fully decomposable" witnesses symmetric measurement semidefinite complexity optimal PPT mixtures analytical expressions block diagonal twirling analytic
m4083  "multipartarticle" witness robustness "PPT mixtures" "fully decomposable" norm incompleteness numerical certification incomplete tomographic measurements PPT 2025
m4084  "permutationally invariant" "PPT mixtures" entanglement witness symmetric extendibility Moroder Jungnitsch three qubits exact permutation invariant GME
m4085  "biseparable" "Genuine" partial transposes PPT mixtures fidelity projector spectral bounds genuine entangled subspaces GHZ W state noise
m4086  "genuine multipartite" efficient entanglement verification "leakage" swaps antisymmetric outside space fidelity entanglement estimation two measurements support
m4087  2026 pair marginals separable certification entanglement witness genuine tripartite 2-body measurements superradiant states W 3 qutrits
m4088  "genuine multipartite entanglement" shared reference frame local flags unknown degrees freedom number conserving quantum optics photon counting modes swap number superselection
~~~

## Correction to pulse transcription

The intended source and explicit comparison throughout were the primary triple of 28E. Its first area is **3π/4**, which is **6π/8**. The initial version of this protocol and the first design search transcribed it as 3π/8. Corrected after checking the signs of the off-diagonal elements against [the fixed target](train-state.csv). The first search was for another state. Retain that setting as a negative calibration control. Its numerical design scores for pair, ordered, exchanged-label and unrestricted searches were .0078593, .0620228, .0569271 and .0620228 respectively. No data were taken. The prospective instrument remains a single test on the original target.

## Follow-up after numerical design, before robustness checks

The two fixed-total sectors suggested a pair of three-component directions with the sign of the final coordinate reversed. [Schwemmer et al.](https://doi.org/10.1103/PhysRevLett.114.180501), PRL 2015, [Eqs. (5)–(6) and following witness](https://arxiv.org/abs/1410.2367), already analyze W and anti-state mixtures using biseparable overlap limits. [Lougovski et al.](https://doi.org/10.1088/1367-2630/11/6/063029), New J. Phys. 2009, [Eqs. (2)–(6) and Sec. III](https://arxiv.org/abs/0903.0851), treat the vacuum and multiple-excitation loopholes in testing mode entanglement by interference. Our target retains both ordered one- and two-transfer subspaces with arbitrary internal labels. Derive a product bound checked on each physical cut, including unconstrained states outside symmetric support. No claim of priority for a witness made of projectors.

Keep the simple candidate with vectors $(1,1,\pm\sqrt3)/\sqrt5$ on the occupied site or the missing site respectively. Assign scores $1/4$ for alignment, $-1$ for the complementary directions and $-1/2$ for zero or three transfers. Keep this one fixed, even if a numerical optimum is better. Test dephasing by Gaussian launch phase errors, deterministic offsets, link mismatch, loss and maximally mixed noise. Check the earlier wrong first pulse and also loss of any internal-label alignment in the analyzer. Report safety limits with every launch retained. Calibrated three-level registers per site, flagged external levels counted conservatively. Bound unflagged errors in the actual instrument separately.


~~~text
m4089  "W" "anti-W" witness "genuine" tripartite entanglement biseparable mixture complementary phased Dicke projector maximal overlap one two excitations opposite phase signs weighted
m4090  "tripartite" "W" "anti-W" states entanglement criteria GHZ no-correlation subspace projection witness coefficients robustness
m4091  genuine multipartite entanglement W state and flipped W opposite phase general projector sum weights biseparability analytical three qubits
m4092  "fully decomposable" analytic witness arbitrary basis occupation preserving mixture of W states and two excitation opposite coherence number sectors biseparability
m4093  "entanglement witness" "W states" double excitation single photon orthogonal modes correlations hidden path tensor biseparable norm sum product bound
m4094  "quantum" entanglement witnesses superselection charge "internal degrees" which time coherence ordered labels mode distinguishability three pulse projector biseparable position of hole
m4095  "three" "multipartite" entanglement projectors multiple W-states min max biseparable joint support witness arbitrary qudits 2026
m4096  conditional multipartite entanglement witness genuine robust projector phased W three-body overlap W and Dicke anti-state correlations biseparability
m4097  "multi-mode" "single-photon" GME witness no assumptions internal label modes paths conditional polarity stored atomic ensembles three partition
m4098  "genuine multipartite entanglement" excitation subspaces witness spectral norm multiple excitations biseparability single-photon path multi-mode qudits internal occupation
m4099  "partially distinguishable" witnesses entanglement internal degrees of freedom qudit local vacuum temporal photons phases three qubits Bell biseparable
m4100  "genuinely entangled" "two-dimensional" W and anti-W subspaces geometric measure projectors overlap 3 qubits
~~~
