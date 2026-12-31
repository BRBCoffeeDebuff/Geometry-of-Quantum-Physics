# 67Q · Can one fixed mixer and changing phases replace 32 different routes?

31 December 2026 UTC · [Source 98525c7d](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/98525c7d114b5ebf6225864ca0715a6252148560) · [Plan](../RESEARCH_PLAN.md)

## Literature and remaining question

In the [67P](brightest.md) heat comparison, remove the setting that bypasses the Fourier mixer. Ask for a sufficient test using only masks and a fixed mixer. Can we tolerate imperfect settings by measuring **relative** basis overlaps without knowing the correct absolute phase? Try also the tempting simpler calibration of the intensity from each individual input mode.

* [Klimov, Sánchez-Soto and de Guise, Eqs. (2.6)–(2.8)](https://arxiv.org/pdf/quant-ph/0410155#page=3), [J. Phys. A](https://doi.org/10.1088/0305-4470/38/12/015), use a Fourier and a diagonal transformation. [Kibler, Theorem 3, Eq. (172)](https://arxiv.org/pdf/1010.5964#page=24), online manuscript, gives the quadratic phase construction and difference sums. [60M](bases-protocol.md) covers designs and nonideal settings. The phase construction is established.
* [Rastegin, Propositions 1 and 3](https://arxiv.org/pdf/1402.7115#page=4), [journal DOI](https://doi.org/10.1007/s11128-014-0869-9), treats mutually unbiased and certain mutually biased bases. Proposition 3 imposes a permutation of selected entries. A largest output need not obey this. Treat the projector norm estimate and its expansion in squared overlaps as existing linear algebra. [67P](brightest-protocol.md) lists later incompatibility and multiport results. The narrower issue is what calibration of actual optics suffices with local withdrawal errors, finite stores and arbitrary input waves. Search includes phase retrieval, steering and observed row overlaps. No priority claim.

## Design before calculation

Keep [67P's](brightest-protocol.md) 31 receivers, 65,536 launches, absorption .50, .02 absolute errors, half-unit stores, unit heat cap, full audit and late independent setting. Use just the 31 quadratic masks followed by the same Fourier mixer. Charge a conservative .210 times the audited energy. Try allowing an average, over distinct pairs of masks, of the worst positive excess of their squared row overlaps over $1/31$ of at most .001. Reject above .010 mean excess with .003 additional adverse change. Require false risk below .001 and primary miss risk below .05. Count simultaneous calibration uncertainty separately. Check the implied precision and cost of measuring transitions, and a blind mode or input whose phase defeats the easier test.

Compare direct matrix products with a Fourier transform of mask differences, exact design, common phase offsets, a dead modulator, duplicated masks, setting-specific phase errors and a calibrated common rotation. Test underresolved modes separately. Use errors from .001 through .1 radians including held-out .007 and .03. Compare the predicted measurement with separate Monte Carlo including vacuum and pairs, coordinate and held-out complex inputs, and the fixed single occupied input control. Seed 67017. Tolerance $10^{-9}$ deterministic and five simulated standard errors. Report loss budget and which invalid settings the test refuses.

## Search log

~~~text
site:arxiv.org "mutually unbiased bases" "phase masks" Fourier transform quantum optics optical implementation quadratic phases prime dimension measuring multiple bases
site:arxiv.org approximately mutually unbiased bases fine grained uncertainty error overlaps upper bounds imperfect measurement calibration projective measurement optical frame potential
site:arxiv.org fine grained uncertainty arbitrary bases purity bound pairwise overlaps "Rastegin" projectors probability upper bound approximate
site:arxiv.org cyclic mutually unbiased bases power unitary group Fourier chirp prime quadratic phase masks optical mode sorter programmable losses
site:arxiv.org "measurement incompatibility" "overlaps" random access codes robustness fine-grained uncertainty imperfect measurements overlap trace optical prepare and measure
site:arxiv.org calibrated transfer matrix fidelity uncertainty relations approximately unbiased optical bases 2026 phase mask DFT crosstalk self-calibrating dimension
site:arxiv.org "mutually unbiased bases" "quadratic" discrete Fourier prime phase matrix columns finite chirp vectors diagonal unitary
site:arxiv.org random phase rotations Fourier measurement complex projective 2-design phase random states Fourier masks prime optical Hadamard
site:arxiv.org quantum measurement uncertainty relation sum of probabilities maximum eigenvalue arbitrary projectors pairwise transition probabilities fine grained
site:arxiv.org "sum" "probabilities" fine grained uncertainty relations mutually biased measurement arbitrary maximum eigenvalues inner product Hilbert Schmidt
site:arxiv.org random phase masks optical detectors speckle single photon calorimetric anti-correlation measured intensities nonclassicality switching phase-only
~~~
