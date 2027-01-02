# 63X · Can sampling a harmonic surface at positive depth be an optical filter?

31 December 2026 UTC · [Source a7e7d7f6](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a7e7d7f68f763cbb998eb40e8cdb5fc92780d616) · [Plan](../RESEARCH_PLAN.md)

## Question and previous work

For the free pulse in [63V](onepath.md), going to depth $y$ in the [harmonic extension](../ActionScale/boundary-proof.md) multiplies its amplitude by $\exp(-y|\omega|)$. Compare the normalized spectral rule of [63R](balancebias.md) with a causal passive scalar time-invariant channel from rest, using $e^{-i\omega t}$ for the forward transform. Check the entire positive axis and a fixed band separately. Distinguish modulus, complete complex transfer up to a common phase and finite delay, and conditioning on successful passage.

* [Dokuchaev, p. 6 preceding Eq. 5 and Theorem 1](https://arxiv.org/pdf/1012.5883#page=6), [Signal Processing](https://doi.org/10.1016/j.sigpro.2011.07.009), gives the logarithmic Paley–Wiener condition and causal approximations to very strong smoothing. See also the [later discrete version](https://arxiv.org/abs/1411.7605). The obstruction for whole-axis exponential attenuation is established analysis.
* [IIT Guwahati, Advanced Hardy Spaces, Theorem 3.10 and Definition 6.7](https://fac.iitg.ac.in/rksri/MA650%20Advanced%20Hardy%20Spaces%20Notes%202022.pdf), lecture notes, cover uniqueness from a positive-measure boundary set and outer functions on the disk. Use a conformal map or a direct half-plane construction. [31R](../Retention/colors-proof.md) treats exact samples and finite bands for causal devices, including an outer filter in discrete time.
* The question here is what these standard results say about a proposed measurement at geometric depth. Searched also by power-law attenuation, later citing work, smoothing and phase transfer. No priority claim. An exact continuum statement is not a precision calculation for an apparatus.

## Comparison

Take $y=\log(2)/2$ in reciprocal frequency units. Use equal action density in the [63U](scaled.md) bands. Compare survival, unconditional lower probability and conditional lower probability for the depth prescription and a causal outer transfer with log magnitude $-y\min(|\omega|,B)$, $B=3$. Include the sign-reversed slope and zero as controls where applicable. Measure the second phase difference at the three probes $0.5,1.5,2.5$, holding out $B=4,8$. Refine spectral integration and independently check the analytic phase by quadrature with tolerance $10^{-8}$. Standard single-excitation optics and classical energy or action transmissions use the same complex transfer with different readouts.

Primary proposal for the fixed $B=3$ completion only. Require absolute calibrated phase error per probe below 0.01 radian and resolve a circular second difference exceeding 0.05 radian. Test low-event rate and total loss on 20,000 launches against the specified model with absolute tolerance 0.03 and total systematic error at most 0.01 per rate. Include misses and instrumental false events.

## Search log

~~~text
site:arxiv.org Paley Wiener attenuation linear frequency causality minimum phase attenuation power law 1 causal impulse response noncausal acoustic attenuation
site:arxiv.org time causal signal filter impulse response prescribed exponential magnitude log Paley Wiener causality Hardy space outer function transfer function necessary sufficient
site:arxiv.org optical filters causal exponential frequency absorption non dispersive constant group delay impossibility band analytic continuation
site:arxiv.org uniqueness Hardy H infinity causal transfer prescribed complex values finite interval Luzin Privalov bounded analytic transfer 2026
site:arxiv.org harmonic extension Euclidean time imaginary time Boltzmann factor photon wave packets filter exp Poisson kernel causality Zeldovich Gross
site:arxiv.org "Paley-Wiener" causal frequency power-law attenuation linear sublinear finite bandwidth photoacoustics 2026
"Paley-Wiener" "attenuation" "linear" causality theorem necessary sufficient frequency power law 1 stable acoustic wave propagation
Hardy spaces Privalov uniqueness on boundary positive measure and theorem outer functions logarithm Hardy spaces pdf Duren bounded analytic
site:arxiv.org causal filter approximation ideal filter linear phase noncausal Paley Wiener theorem causal Hardy theorem Dokuchaev near exponential attenuation 2026
site:arxiv.org near ideal smoothing filters causal exponential decay Dokuchaev near exponential frequency response sharp subideal
"On sub-ideal causal smoothing filters" doi Dokuchaev
"On sub-ideal causal smoothing filters" 2026 followup quasi analytic Paley Wiener filters exponential causal smoothing
site:arxiv.org "Dokuchaev" "smoothing filters" causal subideal continuous time exponential decay band-limited smoothing
~~~
