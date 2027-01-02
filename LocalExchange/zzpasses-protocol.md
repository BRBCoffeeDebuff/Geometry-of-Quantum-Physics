# 88F · How does access to the whole reversible interaction change the cost?

2 January 2027 UTC · [Source 9e4b9a0d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9e4b9a0dfcbff700df09f6d1a0d9a54ac1221415) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim

Same binary hidden setting and unitary as [88C](zzcopies.md). Keep one photon, allow it to revisit the programmed sweep with arbitrary known optical controls, coherent storage and access to its exact inverse. Count every scheduled use of $U(x)$ or $U(x)^\dagger$. Determine the best order of the mean sign error at a **fixed** pass cap. Compare with the same number of prepared states available only at the turn. Also count storage, phase control and losses. This is an explicitly different experiment from waiting for fresh photons.

## Prior and gap

* [Brassard, Høyer, Mosca and Tapp, §4, Theorem 12](https://arxiv.org/pdf/quant-ph/0005055#page=19), [Contemporary Mathematics](https://doi.org/10.1090/conm/305/05215), give amplitude estimation with two reflections. [Drucker and de Wolf, Theorem 1 and discussion](https://arxiv.org/pdf/1008.1599), arXiv version, connect smoothing a phase kernel with uniform approximation. These techniques already achieve inverse-use precision in their settings.
* [Berry and Wiseman, Eqs. (3), (9) and (10)](https://arxiv.org/pdf/quant-ph/0009117#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.85.5098), give the covariant phase measurement and sine state for Holevo variance. [Higgins et al., §1](https://arxiv.org/pdf/0809.3308#page=2), [NJP](https://doi.org/10.1088/1367-2630/11/7/073023), count passes in an interferometer. [Patel et al., Theorem 1 and Fig. 3](https://arxiv.org/pdf/2403.18927), [PRX Quantum](https://doi.org/10.1103/l5y6-6zxv), study coherent tapering for success in a target interval. A fixed phase confidence window differs from classifying every launch with a boundary at the tie.
* Public texts and subsequent variants in metrology, average-case query complexity and filtering. No priority inference for the scaling or the optical tools. Seek a decision law and an explicit coefficient for the pulse and a specified receiver. Avoid claiming the receiver minimizes the coefficient.

## Tests

Use the calibrated centered effect for the second answer and a phase register in a sine window. Compare a flat window, phase erasure, a per-scheduled-pass common transmission of .995 with forced guesses on all misses and the earlier fixed-copy joint optimum. Primary $p=.7,T=4$, repeat .5 at 4 and .25 at 2. At least 2 to 128 register modes. Test the phase-law answer against direct matrix reflections and physical output integration at selected launches to $10^{-7}$ and refine the launch quadrature to $10^{-6}$. Compare the large-window approximation with the largest numerical case to 5% and retain failures. Predict one lab comparison including loss, readout and timing.

## Search log

~~~text
site:arxiv.org threshold decision amplitude estimation approximate counting quantum queries sign of unknown bias coin lower bound average error prior uniform continuous amplitude
site:arxiv.org quantum amplitude estimation average case query complexity optimal phase sine states expected absolute error approximate summation
site:arxiv.org quantum phase estimation threshold interval membership sign phase decision one bit unknown angle average probability optimal time bandwidth coefficient
site:arxiv.org quantum amplitude estimation phase discrimination window sine state average error probability QPE 2026 tapered
site:arxiv.org quantum phase estimation sine state tail distribution cost function Heisenberg scaling ancilla register optimal Holevo
site:arxiv.org multi pass interferometry single photon time phase estimation Heisenberg Higgins Pryde Wiseman no entanglement adaptive multiple passes prior
site:arxiv.org threshold function quantum query complexity average success continuous parameter measured sign quantum signal processing single photon phase optimal probability
site:arxiv.org sequential coherent or parallel channel discrimination unitary unknown continuous parameter local Helstrom query bound adaptive phase distance
site:arxiv.org average case quantum summation query complexity uniform input average error integration amplitude estimation Fejer Jackson kernels
site:arxiv.org Quantum algorithms approximate counting median amplitude estimation Brassard Hoyer Tapp Theorem expected error average
site:arxiv.org quantum phase estimation optimal probability bit strings decision sign of phase interval qubit polynomial bandlimited approximation 2026
site:arxiv.org quantum mean estimation average absolute error phase estimation Fejer kernel Jackson quantum query optimal expectation Drucker Wolf quantum approximation
site:arxiv.org sine state phase estimation sum sin pi optimal Berry Wiseman Holevo covariant measurement probability
site:arxiv.org phase estimation Heisenberg limit sine input state Hayashi Fourier limiting distribution general cost
site:arxiv.org "Quantum Amplitude Amplification and Estimation" threshold decision 2026 approximately deciding probabilities QSP promise gap unknown
site:arxiv.org "Optimal Coherent Quantum Phase Estimation via Tapering" sine state 2026 single qubit phase window
site:arxiv.org mean absolute error quantum phase estimation finite expected error log sine Kaiser window worst case expectation Fejer
site:arxiv.org "phase discrimination" half circle fixed queries unknown unitary average error approximation sign bounded trigonometric polynomials quantum signal processing
~~~
