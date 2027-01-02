# 66R · Can one fixed coherent brightness hide the failure at every splitter angle?

31 December 2026 UTC · [Source dcf58eaa](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/dcf58eaa2470c119fc3c1bd12c1a6c04d829aba4) · [Plan](../RESEARCH_PLAN.md)

## Prior and scope

Keep the [66Q assumptions and unconditional contrast](splitodds-protocol.md). Change the quantifier. Ask for exact equality at every splitter angle in an open interval at just one total mean $L>0$. Look for a bounded diagonal effect with nonzero response. Then ask whether two distinct totals suffice to break the agreement.

* [La Cour and Williamson, §3 and Eqs. (51)–(52)](https://doi.org/10.22331/q-2020-10-26-350) already make a fixed-intensity comparison with a specified classical detector. [66Q's screen](splitodds-protocol.md) includes nearby precedents. Arbitrary number-selective responses are important here.
* [Hadamard factorization, §5 onward](https://people.reed.edu/~jerry/311/hadamard.pdf#page=6), lecture notes, and [Wellershoff, discussion after Theorem 4, pp. 4–5](https://arxiv.org/pdf/2202.03733#page=4), [JFA](https://doi.org/10.1016/j.jfa.2024.110403), give the relevant entire-function method. Reflection of zeros appears in phase retrieval. The reflection here trades intensities $z$ and $L-z$ in a Bernoulli probability constraint. Seek a classification by that symmetry, controlling every Fock coefficient separately. Searches of optics, interferometry, analytic transforms and phase retrieval do not establish priority.

## Comparison

Test a single fixed brightness $L=1$ and hold out $L=2$ with the receiver unchanged. Aim at one-photon efficiency $e^{.4}-1$. Use a diagonal binary measurement with no dark events. Treat arbitrary unconditioned probabilities in the number basis as allowed between zero and one. Also test an ordinary independent per-photon counter at matched efficiency and the balanced split. Try to break the candidate by a change of sign, an invalid coefficient and a second brightness. Compare direct Poisson summation with the analytic formula to $10^{-11}$ and independent binomial splitting at the selected angle. A finite scan cannot prove validity for all coefficients.

Primary measurement at 70/30 and total two. Keep every launch with the four outcomes of 66Q. Use two million launches, seed 66018, test zero mean of the same signed score with threshold .004 and .001 adverse systematic budget. The tuned brightness is a control. Include all means at numerical precision even if the new comparison lacks power.

## Search log

~~~text
entire function Hadamard factorization finite exponential type entire function quotient same zeros multiplicities exponential polynomial order one
site:arxiv.org Hadamard factorization entire functions same zeros exponential type phase retrieval reflection symmetry Akutowicz Walther Hofstetter
site:arxiv.org detectors "Malus" conditional photon number exact classical field independent threshold single clicks fixed intensity Born rule exact polarization
photons "Malus' law" post-selection clicks arbitrary conditional single detection exact intensity local simulation model single photon nonlinear detector
site:arxiv.org nonlinear detectors photon number POVM engineering quantum scissors diagonal threshold tomography tanh logistic singular coherent probability detector response
site:arxiv.org Mach Zehnder interference coherent state exact sinusoid visibility parity detection nonlinear threshold photon statistics binary binning phase sensitivity
site:arxiv.org "single detection" "Born rule" coherent threshold La Cour Malus law probability exact model 2026
site:arxiv.org completely monotone response Poisson transform entire dePoissonization probability generating function inversion binomial thinning detectors
~~~
