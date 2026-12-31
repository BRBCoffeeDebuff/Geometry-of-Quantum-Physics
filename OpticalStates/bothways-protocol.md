# 46M · Does a conjugate local phase repair the fourth-root error?

30 December 2026 UTC · [Source f83b81e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/f83b81e2635e0cb471408dd1db6302fa5db9073d) · [Plan](../RESEARCH_PLAN.md)

## Screen and narrow claim

In [46L](threechecks-proof.md), with correct phase sign, a hidden basis rotation of order $t$ can evade all but a fourth-order failure probability. Add a fourth projection. Keep the balanced input and run the **opposite** quarter turn on the named body. Target the corresponding conjugate optical output. Does the uniform distance between actual and ideal energy distributions become $O(\sqrt e)$ when all four failure probabilities are at most $e$? Can a change of input alone suffice?

* [46L's screen](threechecks-protocol.md) covers pure-state Gram matrices, phase arcs and identity of a tested gate. [46K](twoecho-proof.md) obtains a square-root estimate with a trusted inverse. [46J](oneclock-proof.md) uses the nonnegative half-circle sine. Use these ingredients before introducing additional assumptions.
* [Miklin and Oszmaniec, Theorems 1–3 and Appendix B](https://arxiv.org/pdf/2003.01032#page=12) ([Quantum](https://doi.org/10.22331/q-2021-04-06-424)) and [robust Wigner theorem, Theorem 2](https://arxiv.org/pdf/2306.00730#page=3) ([PRL](https://doi.org/10.1103/PhysRevLett.131.250802)) concern overlap preservation and robust identification with different access and dimension assumptions. [Covariant codes, Eq. (11)](https://arxiv.org/pdf/2111.06360#page=7) compare logic and physical generators under covariance. No logical covariance is granted here.
* [Schuld et al., discussion of generators after the introduction and Fig. 1](https://arxiv.org/pdf/1811.11184#page=2) ([PRA](https://doi.org/10.1103/PhysRevA.99.032331)) use paired shifts to extract derivatives, notably for two distinct eigenvalues. Assuming that spectral restriction here would already assume much of the desired result. Search included recent spectroscopy, code, robustness and gate work. Some results checked only by abstract or excerpts. No originality claim.

## Comparison before tests

1. Keep [46L's three measurements](threechecks.md) and add one opposite quarter turn. Use a common unknown storage and retrieval, trusted optical qubit preparations and projections, a known cap on the intermediate local energy fraction and a calibrated unitary on that body alone. No condition on outcome selection, dimensionality beyond the input, or the number of intermediate energy levels. Compare ordinary unitary evolution, a classical wave analogue and an operation that reads the setting. Try a test on the orthogonal optical input instead and state precisely what any failure shows.
2. Derive a uniform mean transport bound and try to refute its scaling. Test a tilted basis, symmetric deviations, an interior level and a second unobserved environment, including held-out higher dimension. Vary sampling separately from arithmetic error. Check independent matrix-element, channel and counting calculations to $10^{-9}$ absolute error.
3. Use the same .0001 bias and 20,000 fresh launches per setting as before, with zero failures and .01 total one-sided risk by simultaneous binomial bounds over four settings. Include a second precision projection with .000001 bias and one million launches per setting, explicitly as sensitivity analysis. These are not two opportunities for rejection. State if the bound remains useless. Seek a worst-case example for either rate.

## Queries

~~~text
1 robust certification unknown recovery phase shift metrology rotated plus minus Ramsey visibility gate fidelity conjugate phases self-testing logical measurement
2 covariant quantum error correcting codes charge conservation metrology logical physical charge fluctuations sensitivity local phase gates Eastin Knill approximate
3 site:arxiv.org quantum channel self-testing prepare and measure single qubit reversible robustness conjugate phases three projections unknown generator phase metrology
4 site:arxiv.org robust self-testing prepare measure overlap quantum operations optimal dependence square root fidelity qubit coherent phases 2026
5 site:arxiv.org finite difference parameter shift rule two opposite phases expectation exact generator two eigenvalues general spectral bounds
6 site:arxiv.org quantum code metrology phase covariance charge conservation local generators quantum Fisher information arbitrary recovery approximate covariant gates
7 site:arxiv.org sharp bounds interference visibility qubit estimate process fidelity two complementary observables Hofmann finite phase input certification output Gram matrices
8 site:arxiv.org saturation metrological bounds phase estimation reverse time robustness optimal probe bounded generator Ramsey coherence 2026
9 site:arxiv.org quantum process fidelity robustness optimal protocol conjugate probes worst case two-state output unknown operations 2026
10 site:arxiv.org measuring spectral distribution bounded Hamiltonian via quantum phase evolution multiple times expectation value eigenstate support bounds dual certificate positive trigonometric polynomial
11 site:arxiv.org covariant quantum memory optimal clock recovery phase representation certification phase shift logical generator energy spectrum arbitrary recovery robustness two inputs
12 site:arxiv.org two state visibility coherent control gates phase holonomy witnesses generator spectrum unknown qubit channel geometric phase maximal variance fidelity
~~~
