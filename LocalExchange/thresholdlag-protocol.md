# 65M · How much of a frequency-sorted pulse must emerge late?

31 December 2026 UTC · [Source 5d559729](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/5d55972980d976898608e2151ec26eb7cf6c0bee) · [Plan](../RESEARCH_PLAN.md)

## Target and closest known work

Test whether the positive energy thresholds of [65L](timeleft.md) can be implemented by causal stationary linear filters on a full time axis. Replace zero leakage by measured fractions, including complementary exits, and look for a sharp price in the output delay and the fraction emerging before the end of an exponentially growing probe. Search the same question for passive filters, Hardy spaces, local Dirichlet integrals, spectral factors and complex frequencies.

* The logarithm obstruction in [63X](depthfilter.md) and [Dokuchaev, p. 6 before Eq. (5)](https://arxiv.org/pdf/1012.5883#page=6), [Signal Processing](https://doi.org/10.1016/j.sigpro.2011.07.009), already rules out any nonzero scalar channel vanishing on a frequency interval. [Bechhoefer, Sec. V](https://arxiv.org/pdf/1107.0071#page=3), [American Journal of Physics](https://doi.org/10.1119/1.3614039), discusses the minimum-phase and all-pass decomposition. Jensen bounds and outer spectral factors are established, including the analogous first-coefficient prediction formula on the disk.
* [Richter and Sundberg, Michigan Math. J. 38 (1991)](https://doi.org/10.1307/mmj/1029004388), formula as restated by [El-Fallah, Kellay and Mahzouli, Eq. (7)](https://arxiv.org/pdf/2601.04987#page=8), preprint, Ref. 34. The local Dirichlet integral of a scalar outer function already has the logarithmic ratio and the linear correction. [Patel and Michielssen, Eqs. (13)–(14)](https://arxiv.org/pdf/2003.06985#page=2), [IEEE TAP](https://doi.org/10.1109/TAP.2020.3008650), give the weighted sum of output delays in a lossless network. Treat their combination as an application of established results.
* [Baranov, Krasnok and Alù, Fig. 1 and p. 2](https://arxiv.org/pdf/1710.09345#page=2), preprint version, and [Longhi, Eqs. (1)–(3)](https://arxiv.org/pdf/1803.09969#page=1), [Optics Letters](https://doi.org/10.1364/OL.43.002122), consider loading a system by a growing waveform at a complex zero. Here no zero or internal model is specified. The question is a prediction from measured **grouped intensities**, allowing multiple unseen modes in each recorded class. Searches of indexed sources and selected earlier and later references are incomplete. No priority claim.

## Prospective tests

Use a two-output wave analogue on the full real detuning line with time measured in reciprocal units. Put the sorting edge at zero. Use unit incident norm and a probe proportional to $\exp(t)$ until time zero. Measure the fraction already out at cutoff. On independent calibration pulses measure each group's spectral weight averaged on the positive and negative halves with the conditional Lorentzian weight of the probe. Use opposite .99/.01 sorting and a held-out .9/.1 pair. Compare causal filters, a common pure delay, and noncausal real square-root filters with identical magnitudes. Compare direct Fourier propagation or causal series with a separate analytic limit. Check the lower bound for weighted group delay at detuning 1. Resolve boundary discontinuities by separate quadrature and time refinements. Target .005 on pulse energy and $10^{-5}$ on group delay away from the edge.

Use a single preregistered upper test at .99/.01 with 100,000 independent launches per family and seed 65013. Allow .003 aggregate bias in each estimate and .01 sampling margin per quantity. Keep late exits, missed triggers and overflows. Compare one launched excitation and the classical normalized pulse. A failure tests the stationary causal network with counted ports and the supplied calibration. Distinguish envelope frequencies from an exact positive-frequency photon.

## Search log

~~~text
group delay minimum-phase filter bank total group delay logarithmic probability relative entropy Kullback Leibler lossless causal filterbank Bode Wigner Smith delay
site:arxiv.org fractional Laplacian "relative entropy" Carleson's formula logarithmic Dirichlet integral outer functions local Dirichlet inner outer
site:arxiv.org sharp lower bound group delay causal transmission passband minimum rejected power stopband logarithmic attenuation passive Bode gain phase
site:arxiv.org Julia Caratheodory angular derivative vector inner function boundary logarithm Dirichlet local formula filter minimum delay
minimum phase "local Dirichlet integral" logarithm modulus outer functions inequality Richter Sundberg Carleson
site:arxiv.org photodetection causality threshold detector counter rotating click vacuum analytic Hardy causal photodetection dark counts lower bound energy
"local Dirichlet" "outer function" "formula" Mashreghi Kellay Richter El-Fallah Kellay Mashreghi Ransford Carleson's formula boundary modulus
site:arxiv.org "local Dirichlet integral" "outer" derivative Carleson's formula 2025 2026
"generalized Bode" relations group delay ln magnitude minimum phase filter derivative passive logarithmic gain phase separate integrals
site:arxiv.org "group delay" "Bode" logarithmic amplitude minimum phase response derivative minimum delay Bechhoefer
site:arxiv.org Wigner Smith delay time information transmission relative entropy causal scattering Bode Fisher information multiport dwell time
site:arxiv.org "minimum phase" "group delay" filterbank power complementary optimal group delay singular inner factors phase derivative
"Group delay" "relative entropy" allpass scattering logarithmic transmission coefficient unitary matrix causal attenuation inequality
site:arxiv.org "Kramers-Kronig" Bechhoefer Bode minimum phase logarithm group delay
site:arxiv.org "minimum-phase" "group delay" causality pulse reshaping minimum delay shape theorem all-pass
site:arxiv.org filter banks group delay entropy delay spectral logarithm Bode integral sharp inequality local Dirichlet Wigner
site:arxiv.org "The local Dirichlet integral" relation derivative angular measure vector Hardy spaces outer 2026
site:arxiv.org virtual coherent absorption exponentially rising excitation scattering complex frequencies truncated exponential measured energy stored until switch off
site:arxiv.org "complex frequency" delay scattering "energy" dwell time imaginary frequency absorption passive causal pulse eigenfunctions Hilbert
site:arxiv.org exponential wavefront complex frequency optical input scattering strength Poisson integral causal response minimum phase Bode delay optical filter
"A formula for the local Dirichlet integral" Richter Sundberg theorem outer DOI Michigan 1991
Kolmogorov Szego prediction theorem first impulse response squared geometric mean spectrum minimum phase signal spectral factorization theorem
site:arxiv.org Szego prediction error theorem geometric mean minimum energy delay causal filter first tap impulse response information theory
site:arxiv.org classical Bhattacharyya sharp overlap average distributions channel first coefficient inner vector distinguishability frequency filtering delay time kinematic causal routing
~~~
