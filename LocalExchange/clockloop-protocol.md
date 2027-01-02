# 64V · Can one randomized mixer comparison expose every departure from a sinusoidal clock?

31 December 2026 UTC · [Source 1951aac1](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/1951aac12131b234efff6613ecd903ec28af3052) · [Plan](../RESEARCH_PLAN.md)

## Smallest claim and prior work

Use four arms to return one balanced two-color wave at reduced power plus only pure exits. Compare the aggregate clock distributions before and after mixing, weighting the difference by the cosine of a uniform phase knob. Test whether this gives exactly the component outside the constant and first harmonic, even with arbitrary clock measures. Combine with the [64S dark gate](dimclock.md) and propagate finite errors for a prescribed gate. One weighted **measure** is not one scalar test.

* The underlying functional equation is established. See [Bouikhalene and Elqorachi, Eq. (1.4)](https://arxiv.org/pdf/1505.06513#page=2), [published version](https://www.sciencedirect.com/science/article/pii/S0252960216300406) on Wilson's equation and stability. [Spin-bounded correlations, Lemma 2 and Definition 2](https://arxiv.org/pdf/2312.09278#page=8), [Communications in Mathematical Physics](https://doi.org/10.1007/s00220-024-05123-2), treat bounded harmonic content under spin constraints. Here no harmonic cutoff is given.
* [Jayachandran et al., Eqs. (3)–(4)](https://arxiv.org/pdf/2412.07492#page=5), [J. Chem. Phys.](https://doi.org/10.1063/5.0233694), and their NMR references use phase cycling to select coherence contributions. Fourier projection, averaging a group parameter and discrete aliasing are standard. The part examined here is which optical powers and time histograms suffice to read the residual in one fixed input family and bound a bright gate with imperfect color labels. Searches covered experimental interference tests, later work, representations and functional equations. Access to indexed texts is uneven. No originality inferred.

## Prospective tests

Use balanced input powers and the four sign combinations of two real 50:50 couplers. On arm bits $i,j$ use carrier phases $-j\alpha,i\alpha$ with input relative phase $-\alpha$. Check all output intensities, including the blank, by complex matrices. Conventional one-excitation Born and wave intensities with a 1% symmetric tag filter should give zero signed change. Also test independent time and label draws, a thirteenth harmonic with amplitude .8 designed to evade a twelve-step cycle, and a clock concentrated at one phase.

Use independent uniform angles for two groups of 100,000 launches, seed 64022. The sole primary statistic weights the open minus closed mean of $\cos(13\theta)$ by $-4\cos\alpha$. Reject the ideal identity if the absolute value exceeds .12 with total adverse systematic allowance .02. Compare to discrete cycles separately. Check signed values to $10^{-9}$ on sufficiently fine quadrature for trigonometric controls. Also evaluate the [64U](halfclock.md) clock and a finite dark gate of radius $\pi/4$ as diagnostic calculations. Bound what calibration errors cost before drawing a visibility inference.

## Search log

~~~text
site:arxiv.org optical phase cycles randomized phase harmonic projection detection phase cycling spectroscopy coherence pathways phase modulation Fourier sum signals pathway
site:arxiv.org randomized phase measurement projection first harmonic covariant phase distribution Fourier coefficients single photon fringe phase visibility energy color
site:arxiv.org derivation Born rule Fourier phase shifts functional equation interference intensity beam splitter randomized interferometer quadratic form response tomography
site:arxiv.org d'Alembert functional equation approximate cosine functions stability translation circle compact group projection Fourier bounded error averaging
site:arxiv.org visibility path interference arbitrary statistics Fourier modes spin rotations information dimension quantum vs nonquantum degree one rotational boxes 2026
site:arxiv.org "phase cycling" "interference" phase cycle higher-order interference Born rule tests experimental generalized theories visibility bounds
site:arxiv.org "rotation boxes" "quantum" Fourier degree representation probabilities spin half 2026
site:arxiv.org "spin" "rotation boxes" quantum theory trig polynomial Jones Pusey Mueller
site:arxiv.org "phase cycling" higher harmonics coherent multidimensional spectroscopy "cogwheel" Fourier selection 2026
"Wilson's functional equation" cosine stability f(x+y)+f(x-y) abelian group measurable solution cosine sine
site:arxiv.org "Wilson's functional equation" compact group solutions d'Alembert convolution Fourier
site:arxiv.org quantum theory restrictions rotation probabilities "Fourier" spin phase coherence black box 2026
"Solutions and stability of a generalization of Wilson's equation" DOI Elqorachi journal
site:arxiv.org "rotation boxes" 2026 witnesses spin Fourier finite angles trigonometric polynomial noisy
site:arxiv.org tests of higher harmonics optical nonlinear response Born's rule four-port Fourier orders multipath 2025 2026
~~~
