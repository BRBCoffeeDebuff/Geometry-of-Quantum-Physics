# 36A · Can the circuit tests force amplitudes for phase-sensitive states?

29 December 2026 UTC · [Source 8bc2884](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8bc288405da54d3b4d16dff0b2b22cec964e7e97)

Keep the [35Z circuit assumptions](../OutcomeGeometry/passive-proof.md) for at least one reference detector. Add an arbitrary sharp input accessible to waves. Its response can depend on all the phases. Require normalized probabilities on the previously calibrated count basis. Can a non-quantum response survive every optical circuit? Consider finite mode number and no fixed cutoff on occupation. Distinguish positivity tests from deterministic preparations and closure assumptions.

## Prior art and boundary of the question

* [Pregnell, thesis, Ch. 3, Eqs. 3.3–3.4](https://arxiv.org/pdf/quant-ph/0508088#page=40) and [retrodictive state engineering](https://doi.org/10.1080/09500340408232476) describe the one-mode polynomial construction. [Fiurášek et al., PRA 68, 042325 (2003)](https://doi.org/10.1103/PhysRevA.68.042325), [Eqs. 23–25](https://arxiv.org/pdf/quant-ph/0304005#page=5), already give arbitrary finite multimode conditional synthesis.
* **Exact match for the proposed polynomial step.** Aralov et al., [PRX Quantum 7, 020323 (2026)](https://doi.org/10.1103/ktc9-9rjb), [preprint Theorem 1, Lemma 1 and Eqs. 12–16](https://arxiv.org/pdf/2507.19397#page=4). Homogenize with another variable, express a degree $d$ polynomial as $r$ powers, take the coefficient of $\lambda^{d(r-1)}$ in the product of $r$ sums of two powers, then recover nonhomogeneous polynomials. Use this known identity explicitly. Seek a direct vacuum dilation in the reverse direction with the resources proved in 35Z. Deriving the identity again does not count as progress.
* [Multiphoton tomography, Theorem 1](https://arxiv.org/pdf/1806.02436) uses passive optics in a fixed-number sector. [Busch, PRL 91, 120403 (2003), Theorem, p. 1](https://arxiv.org/pdf/quant-ph/9909073) starts from all quantum effects, positivity and additivity. Here the wave kernel already supplies a real inner product. We need to show positivity of the corresponding matrix using physically specified tests, without assuming the effect space. The positive matrix cone, its duality and purity criterion are elementary prior mathematics. [Horodecki et al., RMP 81 (2009), preprint Eq. 48](https://arxiv.org/pdf/quant-ph/0702225#page=23) gives the exact swap witness to use as a failure of local tests.
* Search covered preparation and reverse projection, transfer via Waring powers, tomography, generalized probability theories, earlier results and later citations. Some items accessible only as indexed excerpts or abstracts. No priority claim for combining these results.

## Frozen comparisons and controls

1. Test arbitrary finite polynomial directions in the representation from 35Z. Try direct factorization, then the known auxiliary-variable construction with a contraction extended to a passive unitary and empty ports. Include several modes, different total occupations and limits of finite tests. Separate requiring wave accessibility, norm one, normalization of counts, and independent ancillary preparations. Test the swap witness and an inaccessible component. Compare standard quantum optics with classical randomized matching based only on brightness or on phase-erased alternatives.
2. Work the two-mode polynomial $1+z_1^2+z_2^2$ explicitly. Try an auxiliary occupation four with six separate unit outputs. Compare direct creation paths or independent permanent sums to the polynomial kernel. Check vacuum, unit amplitudes, an erased phase, a sign error and zero coupling. Include one-mode complex roots and a held-out complex three-mode quadratic. Refine occupation truncation and the number of phase samples separately, absolute tolerance $10^{-9}$. No random sampling needed.
3. Primary comparison. Set the second signal mode to vacuum and change the first from amplitude 1 to $i$ relative to the unit coherent reference. All gates count, including failures of the joint event. At equal sample size use the midpoint difference between the coherent and phase-erased predictions, one-sided risk .01 and .0001 absolute adverse bias per setting. Give sample cost, dominant calibration risks, a failure rule and what the contrast can establish. Other variants exploratory.

## Search ledger

~~~text
n8526  linear optics arbitrary multimode finite superposition Fock state preparation heralding photon addition no nonlinearities KLM Dakna polynomial factorization total photon number single photon sources
n8527  arbitrary Hermite polynomial projection linear optics retrodictive quantum optical state engineering projection synthesis coherent reference arbitrary photon number projection Pegg Pregnell
n8528  universal generation of arbitrary multimode quantum states by passive linear optics vacuum detectors polynomial differential operator coherent beams heralded photons
n8529  operational derivation of Born rule positivity arbitrary preparations via tomographic completeness phase space coherent states passive optical circuits generalized probabilistic theories
n8530  quantum state reconstruction nonpositive operator positive on all coherent states does detection generate positive cone quantum effects linear optics generalized probabilistic theory
n8531  "arbitrary multimode" "linear optics" heralded quantum states polynomial Fock superposition analytic projection preparation finite number states
n8532  "arbitrary" "multimode" superposition Fock states projective measurements photon detection state engineering Dakna Fiurasek polynomial factorization photon
n8533  Gleason frame functions self dual generalized probabilistic theory projective basis reconstruction quantum amplitudes positive cone informationally complete tests
n8534  arbitrary projection synthesis retrodictive state coherent reference fields number state superpositions unitary multiport Pregnell Barnett projection synthesis
n8535  photonic states Waring decomposition polynomial creation operator sum powers linear forms ancillary projection linear optics arbitrary multimode state engineering
n8536  linear optical synthesis Waring rank symmetric polynomial product of linear forms ancilla postselection bosonic states polynomial Fock states resources arbitrary homogeneous polynomial
n8537  linear optical state preparation any state homogeneous polynomial extraction roots of unity Waring decomposition ancillary mode arbitrary states
n8538  "Waring" "linear optics" polynomial state generation Fock states arbitrary multimode single photons decomposition homogeneous polynomials
n8539  "linear optics" "Waring" bosonic polynomials photon postselection roots of unity sum of powers polynomial single mode auxiliary state generation
n8540  multimode quantum state optical preparation one ancillary mode projection photon counting polynomial factorization arbitrary linear optics generation stellar representation
n8541  quantum mechanics positive semidefinite cone self dual pure states Hilbert Schmidt norm probability nonnegative all projectors Gleason theorem tomography axioms quantum states
n8542  "Photon catalysis for general multimode multi-photon quantum state preparation" Waring arxiv pdf
n8543  "Waring" "photon catalysis" ancillary mode homogeneous states polynomial coherent optical multiphoton arxiv 2025 2026
n8544  arbitrary N photon state preparation linear optics polynomial postselection homogeneous photon addition Waring rank universality one ancillary mode
n8545  "quantum state" "Waring" decomposition general multimode photon catalysis state generation linear optics polynomial powers ancillary
n8546  "Photon Catalysis for General Multimode" Aralov 2026 PRX quantum polynomial citations state synthesis subsequent developments
n8547  "postselection" "Waring" bosonic states generation linear optics ancilla mode polynomials product linear functions Aralov synthesis photon additions succeeding results 2026
n8548  "quantum state" optical coherent tomography self duality positive semidefinite cone Gleason self dual GPT no restriction hypothesis Born rule derivation from coherent states transition probabilities
n8549  "generalized probabilistic" "linear optics" quantum reconstruction operational coherent states Hilbert Gram probabilities self dual probability cone pure projections
n8550  swap operator entanglement witness block positive normalized flip qubits positive on product states operator Hilbert Schmidt negative entangled singlet
n8551  Gleason theorem generalized measure effects Busch Theorem self dual positive density operators Born rule positive trace one Hilbert-Schmidt purification
n8552  quantum axiom self duality positive cone PSD Hilbert Schmidt positive all pure states transition probabilities reconstruction quantum theory operational
~~~
