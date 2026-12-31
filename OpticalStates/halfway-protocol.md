# 45P · What does the distance to a half-power wave say about coincidences?

30 December 2026 UTC · [Source 83b876a](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/83b876a1fa1826d465568e05c4c5b4dbb1b1d47f) · [Plan](../RESEARCH_PLAN.md)

## Originality and scope

Use the [geometric action on the boundary](clock-proof.md). Compare local inputs $f$ and $f/\sqrt2$ with aligned phases and otherwise identical gates. Ask for the least possible simultaneous click rate at balance given two measured full-input click rates in separate runs, independent residual noise and a lower bound on the **conditional** root probability overlap at each station. Include the limit in which both balanced marginals alone pass that local bound. Seek a sharp result without assuming polynomial degree or differentiability.

* [Pereira, Banchi and Pirandola, Phys. Rev. Applied, Fig. 2 and fidelity bounds on pp. 2–3](https://doi.org/10.1103/PhysRevApplied.19.054030) already give the two-state receiver operating tradeoff, tight on pure inputs. [Van Himbeeck et al., Quantum](https://doi.org/10.22331/q-2017-11-18-33) work with an energy constraint, and [Shi et al., Sec. II](https://doi.org/10.1103/PhysRevA.100.042108) explicitly reduce to preparations with a fixed minimum overlap. These are prior quantum information results. The question here couples **two** conditional binary laws by measuring their coincidence and permits anticorrelated response curves.
* [36H](clock-proof.md) establishes a conditional distance using two matched inputs and clock symmetry. [45N](softturn-proof.md) compares conditional probabilities at infinitesimally separated points along an entire scan. [45O](darkpair-proof.md) constrains harmonics, and [45K](quietshare-protocol.md) includes the earlier optical experiments and the sharp record-correlation loophole. The distance-to-detector step remains an assumption to test. Look for a failure if one uses only the observed rate overlap.
* Search included two-state discrimination, physical energy constraints, measurement overlap, optical anticorrelation, state exclusion and later measurement papers. Some access limited to abstracts or preprints. No claim of priority.

## Comparison before the calculation

1. Fix a minimum conditional squared overlap $s$ in the binary square-root coordinates. For coherent light the value from the sheet would be $\exp[-\mu(1-1/\sqrt2)^2]$ for normalized action $\mu$. Require a single fixed readout at each station for full and half waves, both wings allowed different pre-existing instructions. Optimize the coincidence floor at given sum of full rates, test asymmetric distributions, mixtures and the threshold for an exact zero. Compare an actual single photon, coherent light, a correlated threshold and a known overlap counterexample. Check what a calibrated vacuum or a finite coherent input changes.
2. Try direct angle optimization, positive-effect calculations and a separate mixture optimization. Include $s=0,.5,.75,1$ and $\mu=1,3,10$. Test finite control error. Aim for $10^{-8}$ on resolved equality checks, analyze grid error separately. Determine which joint examples are genuine optical realizations and which use arbitrary abstract binary channels.
3. Primary decision uses a conservative calibrated $s=.75$ (root overlap $\sqrt{.75}$) and three settings, one full at each side and one balanced. Reference efficiency .8 with up to 1% pairs and .0002 independent dark probabilities. Allow .002 absolute bias per measured probability, all trials, one-sided false and miss risk below .01. Include an ordinary coherent comparator and check if the ideal individual rates already challenge the premise.

## Queries

~~~text
1 site:arxiv.org probabilities effect pair states overlap measurement classical fidelity Bhattacharyya coefficient bound separate conditional ensembles amplifier Cauchy Schwarz optical exclusion POVM
2 site:arxiv.org quantum overlap probabilities distinguishability two pure states constrained measurement probabilities fidelity curved ellipse asymmetric hypothesis testing state discrimination overlap bound receiver operating characteristic
3 site:arxiv.org detector independent nonclassical light verification beam splitter quantum coherent probes overlap threshold detector response calibration bounds single photon coincidences partial information
4 site:arxiv.org quantum state exclusion independent preparation assumptions overlap probability ontological models classical fidelity correlation product PBR model loss sampling
5 site:arxiv.org minimum coincidence shared randomness beam splitter half power full power binary effect fidelity bound square root distinguishability classical anticorrelation detector local response
6 binary measurement probabilities overlap of pure states receiver operating characteristics quantum fidelity constraints Bhattacharyya Fuchs Caves probability inequalities
7 site:arxiv.org physical overlap coherent states receiver detection two quantum states energy constrained quantum detector response measurement fidelity coherent states single photon anticorrelation joint optical
8 site:arxiv.org analytic two pure states discrimination error tradeoff exact ROC test optimal type one type two Neyman Pearson perfect discrimination bound Fuchs Caves
9 site:arxiv.org Fuchs Caves mathematical techniques quantum communication fidelity POVM classical statistical overlap minimum quantified theorem probability absolute inner product
10 site:arxiv.org two pure states quantum hypothesis testing tradeoff overlap lower bound equal optimal projection type II probability Landau Pollak angle state distinguishability ellipse receiver discrimination
11 site:arxiv.org energy bound prepare measure semi device independent two pure states overlap probabilities characterization Van Himbeeck correlation inequality optical 2017
12 site:arxiv.org two pure preparations lower bounded overlap classical shared randomness unambiguous state discrimination randomness generation inputs calibration 2025 2026 POVM
13 site:arxiv.org common parameter hidden states convexity quantum behavior prepare measure average overlap conditional probabilities maximal Lagrange constraints discrete fidelity single setting
14 site:arxiv.org click probability optical split variable attenuation no click sector whole weak intensity coherent probe Fock state measures linear response
~~~
