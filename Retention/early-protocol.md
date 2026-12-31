# 31Q · Can a measured spectrum imply an attainable earliest bound?

28 December 2026 UTC · [Source a6e0c48](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a6e0c485a3611039762d4ce94329d6b903981f4f) · [Previous comparison and initial search](echo-protocol.md)

## Literature and overlap

Given the successful polarization operation at each frequency, with loss known in that operation, ask for the largest cumulative arrival probability at each deadline, simultaneously over input histories, fixed analyzers and retained references. Assume causal stationary propagation in slots. The measured spectrum is a matrix polynomial in positive and negative delays. The full cross-frequency operation is unknown. Do not condition away loss. Do not impose the flash histogram from 31P.

* Closest mathematical result is [Dritschel and Woerdeman, Trans. AMS](https://doi.org/10.1090/S0002-9947-05-03814-6), [Theorem 3.3, Eq. (3.9), Theorems 3.4–3.5](https://arxiv.org/pdf/math/0403099). The Schur complement of a Toeplitz Gram operator on an initial segment is the truncated Gram of its outer factor. A bounded analytic operator function admits an inner-outer factorization. [Dritschel and Rovnyak, book chapter](https://doi.org/10.1007/978-3-0346-0347-8_14), [Theorem 2.1, Definition 2.2, Definition 3.1 and Lemma 3.2](https://arxiv.org/pdf/0903.3639), cover polynomial factorization including singular symbols and the maximal positive operator supported on the prefix. The operator bound is prior. We translate the coordinates between a measured quantum operation and a causal filter, and track which physical measurements inherit the order.
* [Ephremidze, 2017](https://doi.org/10.1016/j.trmi.2016.12.004), [Theorems 1 and 2](https://arxiv.org/pdf/1610.06310), classical energy-delay law and matrix coefficient sum version. [Ephremidze and Lagvilava, 2015](https://doi.org/10.1142/S0219691315500137), [polynomial manuscript Theorem 1](https://arxiv.org/pdf/1008.3122), rectangular full-column-rank analytic factor for deficient spectral rank. The transpose matters when changing conventions.
* [Lossless rectangular filter factorizations](https://arxiv.org/pdf/1410.0280), Theorem 3.1, and [analytic causal channels](https://arxiv.org/pdf/2610.32823), Corollaries 4.20 and 4.46. The latter treats multipliers and when a causal unitary completion exists. We restrict the proposed attainable device to a finite polynomial setting and construct a loss completion explicitly.
* See [31P](echo-protocol.md) for earlier single-frequency and two-frequency searches. Additional searches below included matrix prediction, weighted energy, time-dependent postselection, multichannel communications, causality, and recent channel work. Scope limited to accessible manuscripts and some publisher abstracts. No claim of discovering an energy-delay theorem. Test the physical interpretation, especially the gap between an extremal bound and a law of propagation.

## Freeze before calculation

* Use dimensionless delays in clock slots from a calibrated common baseline. Normalize input energy to one. Assess the conjectured simultaneous bound for all cumulative measurements summed over unread paths with one fixed analyzer, including a reference. Compare the same-energy single-slot claim, the actual selection of the fastest response, and a genuinely phase-sensitive timing experiment. Test flat spectra, a rank-deficient polarization matrix, boundary zeros and time-dependent detection. Require a causal passive loss completion prior to claiming attainability.
* Make an optical emulator with two polarizations H,V and two success paths. Before a final path mixer choose diagonal Jones amplitudes $(.60+.24z,.20z)$ and $(0,.60)$ respectively, where $z$ is a unit delay. Use explicit loss paths. Compare to delaying the equal superposition of the two success paths by one slot, then returning to the original basis. Also test a delay of four slots. Inputs include a single H flash, a balanced superposition, two coherent flashes, a retained Bell reference and random complex histories. Hold out unequal delay projections and .73 rad source phase. Compare time stepping, a calculation from the spectrum alone via finite Schur complements and the exact factor, refining lengths and frequencies. Include scalar factors $(1+az)/(1+a)$ for $a=.4,1$ as conditioning tests. Use $10^{-9}$ identity checks, $10^{-6}$ well-conditioned convergence target, seed 3117000. Preserve slow convergence.
* One prospective emulator test of the physical selection claim. Measure H input success by the first eligible slot, retaining late, rejected and missed trials. Test the delayed device against independent metrology of the stated coefficient model. With 2048 independent launches reject the predicted fastest response if the unconditional early fraction is below .27. Allow a total .03 bias in either prediction. Require .01 size and .05 miss or withdraw. Simulate 2048 and 32768 launches for prompt and one-slot variants with seeds 3117001–2 and 99% family binomial bands. No hardware assertion. The mathematical upper bound cannot itself be falsified by seeing less than the bound.

## Search ledger

~~~text
n6327  energy delay theorem for arbitrary input early signal matrix spectral factorization causal filters minimum phase matrix polynomial Loewner order energy sequence translated time bins passive drive
n6328  minimum phase spectral factor outer function partial order prefix causal canonical factor maximum energy Loewner operator factorization Toeplitz operator shorted operator Rosenblum Rovnyak
n6329  energy delay theorem arbitrary input multi channel matrix spectral factor causality innovations tradeoff filter prefix positive convolution square nonsquare matrix Robinson
n6330  outer spectral factorization rank deficient matrix polynomial positive semidefinite singular Fejer Riesz isometry right inner Theorem degree deficient factor Rosenblum matrix polynomials
n6331  completely positive energy delay theorem channels causal quantum spectral factorization earliest impulse photon polarization measured transfer Choi phase all-pole
n6332  minimum phase causal filter maximum cumulative energy equivalent matrix weighted Loewner operator Hardy spaces generalized energy delay theorem finite truncation minimum phase all pass
n6333  Robinson energy delay generalization matrix minimum phase energy finite horizon impulse response all signals finite impulse response partial output max energy multichannel canonical filters causality
n6334  operator spectral factorization maximum inequality Toeplitz polynomial Schur complement triangular factor lower factor prediction outer factorization Dense range Rosenblum Dritschel Rovnyak
n6335  minimum phase outer spectral factor Loewner order initial sections filter contraction Douglas lemma Toeplitz causal maximum response prefix MIMO energy
n6336  "Energy Delay Theorem" "matrix" filters minimum phase signals square spectral factorization Loewner matrix generalization 2024 2025 2026
n6337  Krein operator valued Fejer Riesz spectral factorization rank deficient matrix polynomial optimal outer factor universal property lower triangular convolution inner coisometric Douglas lemma
n6338  FIR matrix filters optimal minimum group delay maximum energy concentration each input multiple channel minimum-phase filters prefix energy Robinson theorem forward causality
n6339  "Schur complement" "outer" Toeplitz projection factorization Theorem 3.1 shorted matrix Dritschel Rovnyak maximal prediction error outer factor polynomial
n6340  "Toeplitz" outer spectral factor maximum "Schur complement" operator factorization georgiou Kolmogorov Szego infimum minimal future energy control prediction
n6341  matrix valued spectral density rational innovations Dritschel maximum early response rank-deficient optimal filters Schur complement operator additive prediction Robinson Causality DOI
n6342  analytic Toeplitz operator matrix factorization equivalent dominance Schur-complement shorted operator maximal S-T Hardy space proof outer A*A
n6343  quantum channels Stinespring causal realization classical frequency response shortest delay energy simultaneous bound minimum phase all inputs coherent post-selection time arrival 2026
n6344  causal paraunitary filter bank FIR lossless complement passive linear optics multiport completion FIR unitary matrix spectral factorization proof cascade polynomial
n6345  "Outer factorizations in one and several variables" Schur complement Theorem Dritschel Woerdeman DOI
n6346  "operator Fejer-Riesz theorem" Dritschel Rovnyak chapter DOI 2010
n6347  "Characterizations of families of rectangular finite impulse response" authors DOI para-unitary systems
n6348  Hasenack Skoric "quantum" time-invariant filters causal Schur kernel frequency preservation theorem pulse minimum delay 2026
~~~
