# 48P · What can an odd or even arrival tell us about hidden pairs?

30 December 2026 UTC · [Source ad11ec5](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/ad11ec5a6a56ced791d7657d3429e88d45925b7b) · [Plan](../RESEARCH_PLAN.md)

## Literature before the extension

* The conversion from two factorial moments to an input single bound is already [PRA 101, 053815 (2020)](https://doi.org/10.1103/PhysRevA.101.053815), [Eq. (13) and text after it](https://arxiv.org/pdf/2002.05937#page=3), exact through two photons. [48O](onein-protocol.md) covers uniform splitting and threshold coincidence calibration. The present question is whether the moments **before** coherent delays are accessible from one observed output without a resolved label.
* [Adamson et al.](https://doi.org/10.1103/PhysRevLett.98.043601), [p. 2, Table I and accessible blocks](https://arxiv.org/pdf/quant-ph/0601134#page=2), treat symmetric and antisymmetric parts from hidden states. [Achilles et al., Eq. (2) onward](https://doi.org/10.1080/09500340408235288) and [time-bin click inversion](https://doi.org/10.1103/PhysRevA.110.023717) treat multiplexing. [Coarse-graining time-bin QKD, Fig. 1 and MZI example](https://arxiv.org/pdf/2607.26772#page=6), preprint consulted, discards detection times to factorize rounds. Here use all launches and both end times. See also [42A](pairblind-protocol.md). Search and selected citation checks limited to indexed text and available papers. Priority unresolved.

## Fixed question and checks

Keep [48O's example](onein.md) and arbitrary label correlations. Resolve each count at the exit into just two classes, odd and even time, with no further splitter. Compare the mean total and the product of counts in opposite classes against the incoming factorial moments. Try two independent binary phase switches shared by arrival class, one shared switch, and a missing endpoint. Investigate whether fewer classes or patterns can suffice for this statistic. Check if ordinary total-number readings at **any** scalar attenuation or phase suffice. Test two, three, four incoming photons, at least three slots and arbitrary time amplitudes, tolerance $10^{-8}$. Investigate why the same construction may fail for third order. Preserve assumptions about count resolution and detector saturation.

Use the two mixtures at [48O's orange point](onein.md) for one proposed comparison at .90 efficiency with independent trials and .001 absolute uncertainty per hypothesis on the probability of positive counts in both classes. Find a binomial decision with both risks below .01. Keep higher-number contamination in the proof and bound it separately in this specific comparison.

## Queries

~~~text
1 time resolved delayed Mach Zehnder tomography arrival coincidences single photon weight unbalanced one output port time bins correlation exchange symmetry hidden labels
2 site:arxiv.org time resolved single port interferometry time-bin tomography unknown multiphoton photon statistics partial distinguishability delay adjacent time bins
3 site:arxiv.org photon counting statistics correlation moments beamsplitter delayed overlap inversion time resolved click measurements arbitrary internal degrees single-photon sources g2
4 site:arxiv.org temporal modes detection hidden degrees of freedom two photon tomography partial distinguishability time of arrival exchange symmetry tomography optical
5 site:arxiv.org time resolved single photon probability pulsed delayed Hanbury Brown Twiss distinguish multimode emission photon number resolution autocorrelation measurement inference
6 site:arxiv.org time bin interferometry photon counting energy bin entanglement witness single output detectors coincidences overlap tomography unequal delay phase time bins
7 site:arxiv.org partially distinguishable two-photon hidden degrees of freedom quantum state tomography accessible coherence Adamson symmetric antisymmetric
8 site:arxiv.org time-bin tomography arrival times single unbalanced interferometer photon qudits upper bounds time resolved temporal state tomography 2025 2026
9 site:arxiv.org photon statistics inversion deconvolution photocounts delay line photon number resolving detector time-multiplexing reconstruction
10 site:arxiv.org photon number photocount inversion single photon probability sharp calibration factorial moments second lower bound time resolved g2
11 site:arxiv.org alternating odd even time bins photon coincidence delay single photon purity autocorrelation hidden distinguishability time bin parity phase randomization
12 site:arxiv.org delay interferometer distinguishability coincidence opposite parity bins photon number measurement pulse train adjacent time-bin QKD security even odd phases
13 site:arxiv.org photon number bounds mean photon number g2 zero single photon probability n (n-1) Grünwald exact lower bound
14 site:arxiv.org measurement of correlation moments photon number photon statistics upper lower bound n photon no assumption single photon weight moment inequalities
~~~
