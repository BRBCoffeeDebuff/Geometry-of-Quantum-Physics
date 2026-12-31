# 69Y · How much hidden space does a nearly uniform reversal require?

31 December 2026 UTC · [Source 8f781b68](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/8f781b68e8f518503869cb863608caab9c92edd6) · [Plan](../RESEARCH_PLAN.md)

## Separate hypotheses

Take the opposite circular component in [69X](compassring.md). For a fixed dipole response with both types of source permitted, each reversal amplitude is $u^t C_h u$. Count all unresolved rows h, including any purification. Compare a continuous but otherwise arbitrary response to this fixed tensor rule. Does a nonzero reversed rate everywhere require five dimensions? Does flatness? Seek the sharp least relative rms intensity modulation for singular five-dimensional Gram matrices. Try the inverse coherent-state frame against pure projectors of missing modes, including real tensors invariant under time reversal. The measured quantity is the unconditional reversed rate.

## Screen

* [Helicity Chern theorem and overlap zeros](skyport-protocol.md) and [69Q](skyturn-protocol.md) apply directly to the difference of the incoming and outgoing lines. [Amiet and Weigert, abstract](https://arxiv.org/pdf/quant-ph/9906099), [J. Opt. B](https://doi.org/10.1088/1464-4266/2/2/309), already imply that exact flatness identifies a scalar spin-two effect.
* [Shmoish, Theorem 2 and highest weight specialization p. 8](https://arxiv.org/pdf/2106.07498#page=8), arXiv version citing Zhang and Donaldson, provides the Berezin spectrum. Divide by five for the unscaled uniform frame. [Mixed-state anticoherence, Eqs. (2)–(4)](https://arxiv.org/pdf/2605.29436#page=2), 2026 preprint, discusses vanishing multipoles. [Spin-two condensates, p. 2](https://arxiv.org/pdf/cond-mat/9908018#page=2), [Phys. Rev. A](https://doi.org/10.1103/PhysRevA.61.033607), use spin length and singlet pairing. [Spin inversion](https://arxiv.org/pdf/1908.04254#page=2), [Phys. Rev. X](https://doi.org/10.1103/PhysRevX.10.041035), distinguishes conservation from covariance. No mechanical spin meter is presumed.
* Searched earlier and subsequent references, tomography, frame conditioning, closest singular states, anticoherence, polarization topology and dimension tests. Full papers where accessible and indexed abstracts elsewhere. The exact test concerns a particular weighted distance from a uniform coherent-state symbol to the boundary of positive effects, not a new spin representation. No priority claim.

## Before computation

Compare the simple smallest-eigenvalue bound to an inverse-frame witness. Attempt exact saturation by removing a real spin-two mode and varying the other four weights. Check tensor and spinor versions, nontrivial chart phases, random complex modes, rank loss, a two-component non-dipole response and insufficient directions. Two quadratures and a direct constrained minimization independent of the candidate. Seed 69025, $10^{-9}$ matrix tolerance and $10^{-6}$ extrema.

Primary design — five Gauss nodes in cosine times nine equally spaced azimuths, 50,000 independent launches at each. Test the hypothesis of at most four hidden amplitudes with fixed tensors. Reject when the weighted rms discrepancy from .60 reversed per launch is below .017. Allow absolute systematic report error .003 at every node and simultaneous sampling error .012. Require false rejection and miss probabilities below .001 against the flat .60 example. Compare simulated experiments with probabilistic bounds. This is one aggregate comparison. Auxiliary stress cases carry no rejection authority.

## Search log

~~~text
site:arxiv.org helicity flipping direction angular momentum topology Chern polarization spin two sphere transversality polarization singularities helicity conversion forward
site:arxiv.org spin coherent states minimal information complete operator reconstruction Q symbol dual frame single spin tomography Weigert
site:arxiv.org spin coherent Berezin transform eigenvalues spherical harmonics frame spectrum dual tomographic information spin direction exact inverse coherent quantization 2
site:arxiv.org generalized coherent-state designs spin coherent POVM spectrum Berezin Lieb overlap measurement operator SU2 noisy tomography 2026
site:arxiv.org spin coherent states "rank" minimum hidden dimension approximate tomography spin two rank deficient estimation Husimi functions purity bounds multipoles
site:arxiv.org helicity flip scatter direction Chern number no zero topology winding angular polarization amplitude backscatter no singularities Jones
"helicity flip" Chern bundle helicity + polarization photons topological spin 2 Chern conversion field polarization singularities back scattering electromagnetic
site:arxiv.org "quantum" dimension witness coherence helicity spin coherent dim certification Husimi rank environment photon angular momentum
site:arxiv.org Chern number difference transition matrix elements obstruction degeneracy optical transitions bundle polarizations Riemann sphere coupling
site:arxiv.org tomography spin "Q function" eigenvalues Berezin symbol coherent state POVM purity symmetric qubit Haar average multipole populations spin dimension
site:arxiv.org spherical designs finite directional witness purity spin-2 tomographic frame icosahedron tight weighted sphere cubature degree eight certification
site:arxiv.org no hiding theorem optimal time reversal spin conjugation complementary channel spin coherent isometry spin 2 quantum reference frame angular momentum reservoir
site:arxiv.org spin 2 anticoherent states Husimi multipole moments lower bounds rank 4 maximally mixed spin purity anticoherence order 3 spherical design
site:arxiv.org most quantum mixed states spin symmetric states "purity" "anticoherent" rank tetrahedron anticoherence spin 2 quantumness 2026
"minimum rank" "anticoherent" spin 2 mixed states rank order anticoherence maximally mixed spin anticoherent subspaces
site:arxiv.org spin coherent POVM frame eigenvalues spectrum higher spin "Berezin" SU(2) orbit 2026
site:arxiv.org spherical tomography tight coherent quantum designs frame measurement spin purity Hilbert-Schmidt stability rank bound
spin 2 coherent states closest singular state maximally mixed Q symbol L2 inradius least nonuniform Husimi 329 pure spin-2 frame upper bound
site:arxiv.org dual spin coherent frame norm maximal variance pure dual Husimi function spin-2 tomography spherical harmonics shadow norm
site:arxiv.org spin 2 anticoherent maximal dual spin Q function spherical multipole strengths mixed states spin 2 time reversal sum of squares maximally mixed
"spin" "inradius" coherent measurement probability set boundary Husimi spherical POVM quantumness distance closest boundary pure states
site:arxiv.org spin coherent quadrupole spin-2 harmonics multipoles "time reversal" anticoherence 2025 2026 2-F 4-F purity
site:arxiv.org spectrum of Berezin transform Gelfand pairs SU(2) Shmoish doi
site:arxiv.org spin-2 phase diagram Bose gas pair amplitude squared spin mean spin spin-singlet time reversal invariants nematic
~~~
