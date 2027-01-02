# 74J · Can one reference reading per launch bound sharing even when the gain is high?

1 January 2027 UTC · [Source 3373e02b](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/3373e02b5c283ca08512eeca1d8ef1822314e0ad) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Keep the independent single-read model of [74I](oneprobe.md) and retain whether the setting studied just one randomly chosen port or both ports. For the latter compare independently randomized signed strengths with a common signed magnitude and with tagging just their sum. Aim to recover a nonnegative measure of sharing from ordinary single reference outputs. No upper calibration on gain or action. Use the matched-mean example at high gain. Also test the coherent alternative of reading both meters with separate probes and compare a direct measurement of energy.

* [Cheung and Lo, §§5 and 7](https://doi.org/10.1016/j.insmatheco.2014.01.001), Insurance: Mathematics and Economics 55, 180–190 (2014). The published abstract and section outline identify the extremal sum and characteristic-function characterization of mutually exclusive risks. Their general formulation allows shifted supports. Here zero is a physical origin. For mutually exclusive nonnegative amounts the forward sum identity for characteristic functions is immediate. Seek one bounded, quantitative contrast and check the converse for a single average. Full publisher text not accessed.
* [Wang et al., supplementary Fig. S8 and pp. 13–14](https://arxiv.org/pdf/1601.05505#page=14), [Science](https://doi.org/10.1126/science.aaf2941), measure joint parity in two microwave cavities with an ancilla. [Choi et al., Eqs. (1)–(2) and Fig. 2](https://arxiv.org/pdf/2601.04591#page=3), preprint, use multimode dispersive shifts in an ion. These establish related instruments, with discrete input spectra and specific coupling laws. Neither establishes the analog sensing or accuracy needed here.
* [74H](randomdial.md) already gives a direct double-reference bound and [74I](oneprobe.md) uses convolution to replace a product at one amount by a single probe. Ordinary trigonometry and this established procedure are the starting points. Screened co-jumps, mutual exclusivity, characteristic functions, full counting statistics, dispersive readout and parity measurements. Selected research and index records only. No priority claim.

## Registered comparison

Only confirmatory challenge. Whole deliveries of one unit with probability .60 against equal splits of total 1.5 with probability .40. Both have mean .60, fixed base gain 100, blank otherwise. Equal conditional port weights for whole pulses. Compare a random single port with tagging both ports by independent signed strengths of [74H](randomdial.md). Treat the sign and magnitude as unobserved by the source until after storage. Assume absolute errors in each measured output rate bounded by .001. For 16,384 launches per type use .999 simultaneous coverage by Hoeffding over four one-sided tails. Reject exclusivity only if the entire confidence box gives strictly positive contrast. Check worst covered power. Simulate 20,000 count experiments and a descriptive 512 per type. Show one direct reference-arm simulation. Seed 74010. Tolerances $10^{-9}$ on analytic identities, five standard errors plus .0001 on simulations.

Include correlated and tiny splits, unequal sensitivities, common signed magnitude, fixed sign, saturated controls, an altered gain on joint trials and a digital dial. Refine quadrature independently, report a physical threshold bound and separate warnings about the instrument from claims about a quantum action unit.

## Search log

~~~text
"characteristic function" "joint" cosine "cos(x+y)" (1-cos) (1-cos) dependence simultaneous jumps signed cosine probability Fourier Lévy positive support
"joint characteristic function" probability simultaneous jumps zero product cos coordinate axes Lévy measure common jumps co-jumps independence test high frequency cosine
"support on the axes" "characteristic function" distribution mutually exclusive nonnegative random variables moments E XY spectral measure cosine joint probability
"mutually exclusive" bivariate risks independent sums "characteristic function" nonnegative risks mutually exclusive lower bound Laplace transform at one point boundary
"joint characteristic function" "cos" probability both nonzero bounded product dependence codifference covariance characteristic function axes test
site:arxiv.org dark port interference photon coincidence characteristic functions dispersive joint measurement photon numbers two cavities parity joint Ramsey phase photon moments
site:arxiv.org energy deposition "joint characteristic function" qubit interferometry two commuting observables full counting statistics sum and difference energy Ramsey product characteristic function
"joint parity" two-mode photon-number dispersive Ramsey single ancilla joint photon number interferometry cat state two cavities
site:arxiv.org "Schrödinger cat living in two boxes" joint photon parity Ramsey probe two cavities joint Wigner function
"joint parity" "single ancilla" cavity Ramsey photon sum photon numbers 2026 Wigner tomography cavity individually joint parity protocol
dispersive Ramsey tomography two mode joint number distribution characteristic function qubit probe two field modes Ramsey variable times photons circuit QED 2026
site:arxiv.org two cavities controlled phase one ancilla joint photon numbers tomography dispersive interactions sum and difference measurement
"mutual exclusivity" nonnegative risks strict convex function sum expectation distribution inequality theorem characterisation Dhaene Hu Yin
"cosine" covariance positive "characteristic function" Pólya type cosine transform compact support autocorrelation characteristic inequality cosine two frequencies triangular density
site:arxiv.org Fourier transforms characteristic function inequality "cos" covariance positive cosines Nikolayev characteristic positive definite Gneiting Askey cosine product inequality
"Characterizing mutual exclusivity" "Theorem" characteristic function sum filetype:pdf mutual exclusivity strongest theorem 2014 Cheung
site:arxiv.org mutual exclusivity characteristic function sums nonnegative risks theorem sum actuarial science Cheung mutually exclusive random variables
"characteristic function" "mutually exclusive" sum theorem Cheung characteristic identity Laplace random variables Yin equality
site:arxiv.org simultaneous jumps cosine covariance cos dependence function random Fourier transforms asymptotic independence characteristic function uniqueness support axes
site:arxiv.org Ramsey "Multimode Fock-State Measurements" trapped ion dispersive shifts 2025
"full counting statistics" two harmonic oscillators joint characteristic function Ramsey interferometry phase measurements ancillary spectroscopy 2026
~~~
