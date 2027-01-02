# 89R · Can one mean squared intensity certify a pulse shape in a high band?

2 January 2027 UTC · [Source 49dc6acd](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/49dc6acd648b9081f6834c93ec179ae340a54876) · [Plan](../RESEARCH_PLAN.md)

## Nearest result

The [joint prior screen](signedcube-protocol.md) preceded the signed reading and the envelope proposal. The closest theorem is [Eisner and Tao, J. Anal. Math. 117 (2012), Theorem 1.2 parts 1–2](https://arxiv.org/pdf/1012.3509#page=7). For $k=2$, the fourth power of the interval norm is exactly the ratio of measured to ideal fourth moment for flat spectral magnitudes. Equality gives an affine phase and near equality gives an $o(1)$ mean absolute distance as the defect tends to zero, for sufficiently large intervals. Count both implications as prior. The remaining target is a linear bound on **mean squared** distance with an explicit finite constant for every band size and a calibrated rejection rule. [89P](wraptime.md) provides a triangle estimate on a positive interval. Can symmetric rows of phase combinations reduce this problem to that one?

Followed the interval work to [Fan and Konieczny, Prop. 4.1](https://arxiv.org/pdf/1806.04267#page=13), [published version](https://doi.org/10.1112/blms.12245), where the later structural conclusion uses a digit-multiplicative sequence. For physical precedent see [Dwapanyin et al., Fig. 3(c,d)](https://arxiv.org/pdf/2009.07606#page=4), [JOSA B](https://doi.org/10.1364/JOSAB.396938), who compare integrated second-harmonic intensities of pulses with equal energy under different compression techniques. Also see the rectifier optimization and resonant counterexample in the joint search. Finite phase matching, spectral filters, resonances and noise can change the observable. Searching uniformity norms, majorants, integrated power and pulse compression did not establish novelty or exclude an earlier quantitative estimate.

## Registered comparison

Classical coherent wave and normal-ordered coherent-state comparator, fixed positive magnitudes, consecutive frequencies with identical spacing. Two freely fitted angles, offset and slope. Compare residual squared phase chord error $F$ with the fractional deficit $e$ in period-averaged squared intensity. Target $e/12 \le F\le(200/3)e$ with a finite-size upper factor $100(2d^2+1)/(3d(d+1))$. Work independently in the time domain, by sum-frequency convolution and by autocorrelations. Compare the affine fit on a refined time grid and small-degree polynomial stationary points. Reject identities or inequalities beyond $10^{-9}$ after the stated analytic grid allowance. Try all sign patterns through nine tones, fourth roots through five tones, chirps, random profiles and one flipped tone. Reserve 257 tones and 20% spectral ripple. Seed 89018.

Break the comparison with gaps, uneven weights ignored, finite sampling, limited beat bandwidth and an unknown phase offset. Include a comparison against integrating the intensity itself. Grids and deterministic examples are diagnostics. Primary test at $d=16$, one stable waveform. Test $F\ge0.04$ at one-sided level 0.005 using the finite coefficient above, 1,600 independent period readings with calibrated sub-Gaussian noise proxy 0.002 in the normalized reading and absolute systematic budget 0.00012. Allocate the other 0.005 to [89Q](signedcube-protocol.md). This is a design for an analogue, without evidence of achievable hardware precision.

## Search log

~~~text
"Theorem 1.2" "Eisner" Tao "intervals" quantitative near-extremisers norm polynomial phase near maximal Gowers interval
"99% inverse theorem" "intervals" Gowers uniformity quantitative Tao phase polynomials Eisner
"quantitative" "near-extremisers" "Gowers" Host Kra norms quantitative polynomial phase interval additive combinatorics U2
"U2" near extremizers L4 "interval" stability discrete Fourier transform quantitative near arithmetic progression kernel phase norm Dirichlet
site:arxiv.org "near extremisers" polynomial phase Eisner Tao interval norm quantitative close 99 inverse Gowers 2026
site:arxiv.org "near-maximal" "Gowers" functions phase polynomials Eisner interval quantitative 2025
site:arxiv.org "Eisner" "near-extremizers" Gowers near maximal functions interval stability polynomial sequences rigidity Gowers uniformity
site:arxiv.org integrated SHG intensity autocorrelation phase pulse compression spectral phase alignment measured phase stability bound transform-limited
site:arxiv.org sharp Fourier coefficient stability Hardy Littlewood positive majorant problem L4 trigonometric polynomials near extremizer norm
site:arxiv.org "Gowers" "99%" inverse theorem almost all parallelograms polynomial phase nilsequences interval 2026 quantitative
site:arxiv.org near-extremizers of convolution inequality intervals discrete phase spectral functions additive energy Majorant Freiman homomorphisms
site:arxiv.org "fourth moment" peak amplitude multisine wireless power transfer nonlinear fourth-order phase matching flat spectral frequencies gain 2025
~~~
