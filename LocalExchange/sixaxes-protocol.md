# 64I · Can finite storage hide the imbalance of a continuous wave?

31 December 2026 UTC · [Source 42c8820f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/42c8820f02a6e19cd5f16e0bd6b5ae22885b73c3) · [Plan](../RESEARCH_PLAN.md)

## Prior and scope

Let pulses carry arbitrary two-component classical waves, with additional unresolved common modes. Test the imbalance in the **energies paid out** at two fixed meters after physical randomization of a polarization analyzer. Allow bounded internal energy to pass between launches, including over block boundaries. Compare repeated one-quantum inputs of the same nominal unit energy. Look for a bound conditional on the past even when the input polarization adapts.

* [30Q](../Absorption/balance-proof.md) solves fixed equal supplies using reflection. Apply its alternating counterexample to [64H](minpower.md) before investing in that extension. The unresolved part is variable unknown supplies to the two meters, whose imbalance can itself fluctuate. [Khrennikov, §2, Eqs. (2)–(3)](https://arxiv.org/pdf/1412.8036#page=6), J. Russian Laser Research 36 (2015), uses threshold hitting. That can give a tag without paying an energy. [Peters et al., pp. 5–6](https://doi.org/10.1007/s10701-014-9857-2), Foundations of Physics, compare classical field models using correlations.
* [Heersink et al., Eqs. (1)–(4)](https://arxiv.org/pdf/quant-ph/0410142#page=2), [Optics Letters](https://doi.org/10.1364/OL.30.001192), give rotated Stokes differences and their noise. [Ling et al., Eq. (1)](https://arxiv.org/pdf/quant-ph/0511053#page=3), [Journal of Modern Optics](https://doi.org/10.1080/09500340600674242), use tetrahedral projections for polarimetry. Take all rotation and frame identities as prior.
* [Zhang, Glancy and Knill, p. 4](https://arxiv.org/pdf/1108.2468#page=4), [Physical Review A](https://doi.org/10.1103/PhysRevA.84.062118), review Gill's martingale treatment of memory and develop a stronger test for Bell data. Here the random settings control **incident energies**, unobserved individually, and the statistic is a sum over paid differences. This is a one-laboratory energy test. Searched earlier and later work including recent threshold models. Indexed records and accessible papers only. No priority claim.

## Prospective test

Use a fresh uniform choice among the six signed Cartesian Stokes directions after each field is fixed. Keep the two meters physically fixed. Require an independent conditional second-moment ceiling of 1.02 in squared energy units on the continuous input, allowing an equivalent average bound within each block given its start. Each meter holds up to two units. Allow aggregate unbalanced flows, untracked loss and absolute read error up to .003 per launch averaged in each block. Include all quiet intervals and work supplied in recovery. Investigate whether the second-moment premise can later be removed.

For 10,000 successive blocks of 256 launches, subtract the entire allowance for storage changes and flows from the absolute block imbalance, floor at zero, square, divide by block length and cap at 6. Reject the specified wave supply for a mean above .45, with sampling risk below .01. Compare ideal unit photons and 99% independent capture with blanks kept. Additional checks at 64 and 1,024 gates, unequal direction sampling, knowledge of the new setting, and hidden burst energy are diagnostic. Require deterministic agreement to $10^{-10}$ between enumeration and a second method. Check direct complex Jones optics, simulate one adaptive feed with seed 64009, and retain the full failure example even if the new design fails.

## Search log

~~~text
site:arxiv.org two setting single photon Mach Zehnder detectors memory local energy storage swapping outputs fair random optical fields coincidence calorimeters
site:arxiv.org detector memory loophole beam splitter single photon detection anticoincidence threshold accumulative energy classical random fields storage
site:arxiv.org energy storage martingale stochastic control variance mismatch finite buffer bounded random walk balance multiple outputs randomized routing
site:arxiv.org "memory loophole" random choices optical martingale test block energy covariance detector local hidden variables
site:arxiv.org random port swapping energy fluctuations balanced detection quantum noise shot noise homodyne classical waves two settings interferometer single photon
site:arxiv.org "threshold" "accumulated" energy hitting time waves photon detectors beam splitter Grangier memory classical 2026
site:arxiv.org balanced detector output ports exchange randomized complementary phase settings shot noise classical photodetection storage martingale beam splitter variance 2026
site:arxiv.org randomized phase single photon beam splitter classical energy splitting random photodetector energy variance cosine Malus law storage charges threshold model Khrennikov
site:arxiv.org Khrennikov threshold detection accumulation model classical waves hitting time beam splitter detector energy threshold comparison Peters 2014
site:arxiv.org balanced random phase homodyne intensity difference variance two orthogonal quadratures SU(2) classical Stokes optical nonclassicality photons
site:arxiv.org classical fields integrators photon events local threshold accumulation correlations Santos 2025 2026 memory photodetection energy
site:arxiv.org Gill 2003 memory martingale Bell test random settings 2025 optional stopping efficient
site:arxiv.org convex comparison simple random walk bounded martingale sharp Hoeffding inequality convex function Rademacher
site:arxiv.org polarization stokes variances classical optical field degree polarization shot noise total variance three orthogonal directions single-photon SU(2)
site:arxiv.org "Stokes" "tetrahedron" classical polarization variance energy tomography single photon polarimeter four directions
site:arxiv.org random optics Haar projective 2 design classical intensities variance vector energy per port mutual unbiased bases sum collision probabilities
~~~
