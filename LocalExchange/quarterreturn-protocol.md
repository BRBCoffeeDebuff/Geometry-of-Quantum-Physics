# 74K · Can the original reset measure genuine sharing with no extra phase probes?

1 January 2027 UTC · [Source 9a1038b4](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/9a1038b49fff87df54d60d6e309ffb88b93555d2) · [Plan](../RESEARCH_PLAN.md)

## Originality and existing evidence before computation

Return to [Note 12](../PhaseRouting/README.md) and the [two notions of return](../PhaseRouting/FollowUp/audit.md#fixed-input-tracking-and-two-notions-of-return). The reset has a central-column probability equal to the squared modulus of a three-term sum with the actual deposit fractions as coefficients in this model. Compare equal versus opposite quarter-turn offsets at the two ports. Seek the contrast isolating shared deposits and the strongest statement from the opposite setting alone for substantial sharing. Test without measuring the hidden channel or identifying a tie. Distinguish an ensemble of coherent classical trajectories from the occupation probabilities in a passive one-excitation quantum network.

* [Gärttner, Hauke and Rey, Eq. (1) and the Frobenius norm directly above it](https://arxiv.org/pdf/1706.01616#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.120.040402), give the more general evolution, phase rotation and reversal measurement of coherence intensities. For a rank-one state the squared off-diagonal modulus is already the product of occupations. This is a direct prior result. [Three-path interferometry, Eqs. (4)–(5)](https://arxiv.org/pdf/2104.11577#page=3), [NJP](https://doi.org/10.1088/1367-2630/ac2451), also isolates pair terms with different path transmissions. Phase cycling and ordinary interference are established methods.
* [Note 13](../PhaseRouting/FollowUp/deposits.md) already controls simultaneous transfer using direct readings. [Test B](../PhaseRouting/FollowUp/experiments.md) studies return at fixed ties with phases 0 and $\pi$. [74J](portproduct.md) uses a more complicated added reference to detect sharing. The question here is whether two settings of the existing reset eliminate center contamination and whether just one gives sharp lower limits on sharing. No priority claim. Searched phase cycling, higher-order coherences, three-path interference and visibility bounds including later work. Selected texts or index records only.

## Comparison and checks

* Keep equal links, the specified smooth 70/30 sweep, uniform inputs and phase-independent reset. Fix $(\pi/2,\pi/2)$ and $(\pi/2,-\pi/2)$. Reaggregate the [archived triples](../PhaseRouting/FollowUp/joint.csv.gz) at every stored grid size and duration. Original data commit 1b7fc4fc5752d413b5fb76ce025f54ce51242d8a. Existing 20% sharing bands and the tie calculations are prior, not held-out. Compare with a new forward and reset integration driven by the matrix, not the product formula. Include zero coupling, a literal inverse, unequal links, a phase error, an imperfect reset and short and long sweeps. Compare a distinct solver on selected points. Check symmetry, probabilities and residuals with temporal and grid refinement separately. Algebraic tolerance $10^{-9}$, target $10^{-6}$ for selected converged numerical readings. Use independent optimization on the output simplex.
* The sole statistical design asks if more than 75% of preparations have **both** deposits greater than .20 at $T=8$. This is a prospective reduction in required readout, prompted by the known certified interval. Use one opposite-turn central return per trial without thresholding, bounded in $[0,1]$. Use 32,768 independent launches, bias allowance .003 on mean return, one-sided .999 Hoeffding coverage. Reject a sharing fraction at or below .75 only when the derived lower bound exceeds .75 after uncertainty. Use a binary reference with the same mean as a noisy comparator. Check power for sampled mean plus worst bias with 20,000 repetitions. Include a descriptive 512. Seed 74011. Simulation differences within five standard errors plus .0001. A different reset or physical readout invalidates these claims about deposits.

## Search log

~~~text
two opposite quadrature phase tags interference isolates pair product three paths untagged background "phase cycling" amplitude product π/2 difference signed
"phase cycling" "interference terms" select two arms desired coherence third arm pairwise intensities three path interferometer phase difference real positive coherent reference
site:arxiv.org "three-path" interference pair contrast multiport interference coefficients phases third order Sorkin all open phases
site:arxiv.org "Loschmidt echo" phase kicks participation ratio probability correlations survival amplitude squared eigenstate populations average pairwise product phase shift coherences
"out of time" probabilities occupations phase kick fidelity interferometer real probability product single excitation inverse unitary randomized phases controlled gate
pairwise distinguishability populations multi-mode interferometer "phase shifters" signs multipath visibility third background phase cycling quadrature +pi/2
"multilevel" "phase cycling" coherence select multiple pathways minimal phase cycling semiconductor spectroscopy four pulse Fourier signs
binary action sharing lower bound population imbalance central remainder destructive interference probability two paths quadrature central interferometer quantum routing adiabatic
site:arxiv.org Multiple quantum coherences Loschmidt echo squared modulus off diagonal populations Fourier decomposition phase rotation state overlap Gärttner Hauke Rey 2017 2018
site:arxiv.org "multiple quantum" single excitation coherence phase encoding return probability density diagonal overlap double quantum order selected phase shifters populations
site:arxiv.org multiple quantum coherence intensity single particle pure state product occupation return survival probability interferometry phase encoding second Fourier harmonic
site:arxiv.org multipath interferometer phase cycling coherence measure Gouy complex hypercomplex three arms phase reference cosines Peres pairwise interference phase controls
site:arxiv.org "phase cycling" minimal phase cycles "pathways" phase modulation coherence selection phase dependence signal pathways Tan
site:arxiv.org phase shifts pi/2 relative phase combiners extraction third-order interference coherent background all arms open pair coherence three slit signals
site:arxiv.org quantum coherence echo Fourier multiple quantum coherence intensities phase cycling few measurements fidelity estimation 2026 discrete phases entanglement 2025
"phase cycling" "coherence pathways" quadrature population echo measured simultaneous phase selective signals two measurements double quantum NMR Ramsey
"two settings" "coherence" "multiple quantum coherence" few phase samples second order fidelity quadrature echo product single excitation interference
"three-port" "interferometer" "quadrature" power imbalance lower bound dark output splitter central population imbalance arm intensity visibility three beams
site:arxiv.org quantum state certification bound interference visibility path probabilities multipath visibility distinguishability duality relation asymmetric interferometer path distinguishability quadrature residual
"phase cycling" "multiple-quantum" least number phase steps second order coherences selection quadrature 2026
~~~
