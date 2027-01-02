# 63N · Can a fixed number of returns recover the phase of two separated frequency bands?

31 December 2026 UTC · [Source f27e37b1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f27e37b1064cdcb873d2eb3a2401ae5879349bd5) · [Plan](../RESEARCH_PLAN.md)

## Prior and open comparison

Remove the compact time support of [63L](centroid.md) and [63M](third.md). Use two equal flat normalized amplitude bands of width $w$ and center separation $D>w$ in strictly positive angular frequency. Prepare a pure equal superposition with relative phase zero or $\pi$. Supply $n$ independent labeled copies sharing an unknown time origin. Compare direct arrival differences, and all decisions commuting with the common shift. Test where the sums of the occupied frequency intervals first overlap, including equality.

* **The direct timing ambiguity is known.** [Jaming and Kolountzakis, Theorem 2.4 and proof, pp. 154–155](https://nyjm.albany.edu/j/2003/9-12.pdf#page=6), NYJM 9, already use precisely a squared sinc multiplied by $1\pm\cos$ to give identical correlations of any prescribed finite order. Eq. 2.5 and Lemma 2.6 use support sums and uniqueness given every order. [63M](third-protocol.md) states their finite-time result. Claim no priority for this construction or the support idea.
* [Marvian and Spekkens, discussion before Proposition 1](https://arxiv.org/pdf/1312.0680#page=5), [PRA](https://doi.org/10.1103/PhysRevA.90.062110), discuss the zero mode of an invariant operator for the circle. [Hiai, Mosonyi and Hayashi, Example 6.5](https://arxiv.org/pdf/0904.0704#page=25), [JMP](https://doi.org/10.1063/1.3234186), use total weight for tensor powers of pure states. [63K](origin-protocol.md) and [53T](../OpticalStates/morepulses-proof.md) discuss invariant tests. Treat these methods, Helstrom's formula and convolution of uniforms as standard.
* The remaining calculation is whether **every** invariant joint instrument is blind before a sharp threshold, what contrast is possible there and whether a direct difference measurement reaches the threshold. Selective indexed and manuscript searches including related and later work. No priority inference.

## Before computing

In width units set $D/w=2$. Primary score is the cosine at angular frequency $D/n$ of the sum of arrival times relative to label one, for pairs and triples. No timing cut in the ideal model. Verify contrast by direct Fourier integration of time intensities with increasing range and discretization, and sector trace distance independently using frequency cells and density or quadrature. Include held-out separations $1.5,2.5,3,4.5$ and test the endpoint and a common shift. Require agreement to $10^{-8}$ for refined continuous formulas and $10^{-3}$ for refined finite truncations, recording failures. Keep the probability mass outside any finite window. Account for the cost of the ideal spectral edges.

Proposed four checks use two signs and both train lengths, 300,000 independent trains per setting with clock error, losses, finite aperture, spectral imperfections and other systematics bounded by 0.002 per score. Count failed trains as zero. Reject a discrepancy above 0.010 for any mean. Compare to ordinary normalized classical powers as well as the single-excitation readout.

## Search log

~~~text
site:arxiv.org k-deck real line separated spectral bands cos modulation Jaming Kolountzakis arbitrary k correlations reconstruction non translated functions compact Fourier support
site:arxiv.org bispectrum phase recovery disconnected frequency support high order polyspectra uniqueness spectral gap bandlimited signals phase invariants time translation
site:arxiv.org time translations energy superselection indistinguishable relative phase disjoint spectrum copies coherence energy sector bands repeated states
site:arxiv.org characteristic function phase retrieval correlation k-deck nonnegative functions finite order band-limited positive pulse ambiguity trispectrum
site:arxiv.org multispectral time reference frame photon two separated bands discrimination relative phase multiple copies total energy convolutions
site:arxiv.org collective copy discrimination U1 phase asymmetry total energy quantum coherence separated bands identical spectrum phase reference tensor product
site:arxiv.org "triple correlations" compact support Jaming Kolountzakis Yellott arbitrarily many correlations finite order 2026
site:arxiv.org G-invariant measurement orbit separation degree abelian phase recovery multireference alignment sparse support additive combinatorics 2026
"k-deck" real line functions reconstructions finite Fourier support k-1 separated intervals triple correlations discrete constructive theorem
"phase" "time-translation" quantum reference frames copies inaccessible coherence activation distinguishability superselection rules phase time total energy quantum states frequencies
relative clock coherence blocks quantum no external reference inaccessible activation identical copies modes asymmetry Marvian Spekkens time translation symmetry
site:arxiv.org modes asymmetry tensor product Spekkens Marvian frequency normal modes pure symmetries resource theory 2026
site:arxiv.org Chernoff group symmetry pure states asymmetry distinguishability Hiai multiple copies distinguishable group invariant measurements invariant discrimination states same orbit
~~~
