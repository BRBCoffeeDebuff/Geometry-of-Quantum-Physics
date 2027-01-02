# 84G · Can a sweep of three-frequency comparisons determine the wave coordinate without a power-law ansatz?

2 January 2027 UTC · [Source 6b347010](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6b347010f4f1a8a0060cdf08aa4c0e4b015cd3c4) · [Plan](../RESEARCH_PLAN.md)

## Claim and closest result

Keep [84F](returnlines.md) with a continuous nonvanishing response $H(\omega)$ of unrestricted magnitude and phase on a positive band, extended by conjugation. Sweep the triples $x,2x,3x$ that fit entirely in the band. Measure both up/down magnitude ratios, compare the two adjacent up/down phase ratios, and check the signed five-factor phase. Ask what remains beyond a real normalization and choice of clock origin, and how wide the band must be. Test fragility to positive tolerance even for a continuous sweep.

* Fine and Wilf, [Uniqueness theorems for periodic functions](https://doi.org/10.1090/S0002-9939-1965-0174934-9), Proc. AMS 16 (1965), 109–114, Theorem 3 as reproduced in [Shallit, slide 8](https://cs.uwaterloo.ca/~shallit/Talks/fine6.pdf#page=8), give the sharp sum-of-periods length for irrational periods. This is the mathematical core and is prior. We apply it on a logarithmic band after solving the unknown complex phase branches.
* [40U](../OpticalStates/octaves-proof.md) and its [screen](../OpticalStates/octaves-protocol.md) already use a second dilation to break a discrete scaling freedom in a different operator model. [63L](centroid-protocol.md) credits related reconstruction from correlations. [Variable electro-optic shearing interferometry](https://arxiv.org/abs/2207.14049), [Optics Express](https://doi.org/10.1364/OE.471108), concerns measurement of spectral phases. [84F sources](returnlines-protocol.md) concern reciprocity and phase products. These do not supply a general causal device law.
* Searches covered later extensions, multiple shear, bispectral phase, identifiability and approximate periodicity. Selected manuscripts, slides and abstracts only. No priority inference.

## Fixed checks

The nominal magnitude ratios at 2 and 3 are 2 and 3 in up/down field amplitude. Adjacent complex up/down ratios should have identical phases and the product used in 84F should point to $+i$. Check a minimum candidate bandwidth ratio of 9. Construct an exact alternate response on a ratio of 8, keep it fixed and test the enlarged sweep. Use random reciprocal line factors and harmonics. Try unknown delay, missing phase comparison, nonconstant response, a finite grid and an increasing sequence of functions with oscillations in log frequency. Require direct transfer and independent predictions to match to $10^{-9}$ at moderate frequencies. Separate exact identification from a finite precision design based on log magnitude errors of .01, and state if even a full continuum would be insufficient at that tolerance.

## Search log

~~~text
site:arxiv.org bispectrum phase retrieval additive phase bicoherence uniqueness up to time delay Fourier triple correlation theorem sparse frequency recursive phases
site:arxiv.org discrete scale invariance incommensurate ratios power law log periodic function with two scale equations
site:arxiv.org selfsimilar operator homogeneous fractional derivative translation invariance causal operators identification Fourier frequency response Hilbert transform
"frequency response" log periodic scale invariance incommensurate dilations two ratios characterized power law functional equation
site:arxiv.org phase transfer retrieval sign ambiguity two frequencies phase unwrapping closure invariants spectral reconstruction delay
site:arxiv.org blind system identification Wiener Hammerstein shift scale unknown linear filters multiplication signal ambiguity phase identification
real continuous function defined on interval two incommensurable periods length sum sharp local periods Fine Wilf theorem restricted periods
continuous "incommensurable periods" "interval" constant sum two local periods restricted irrational rotation Fine Wilf
"two incommensurable" periods interval length periodic function continuous local factors theorem irrational translations real
site:arxiv.org "Fine-Wilf" "real" periods continuous functions interval local translation period incommensurable
site:arxiv.org dual shear spectral shearing interferometry phase reconstruction two incommensurate shear frequencies ambiguity period
site:arxiv.org SPIDER periodic ambiguity phase reconstruction multiple incommensurate shears spectral frequency electro-optic pulse characterization
Fine Wilf "functions" "real" uniqueness periodic functions original theorem 2 1965 continuous sharp p+q uniqueness target
"The uniqueness of periodic functions" Fine Wilf continuous real line theorem 2 irrational numbers real periods original longer interval
site:arxiv.org Fine Wilf continuous functions real periods uniqueness incommensurable note Fine Wilf second theorem length
"Uniqueness theorems for periodic functions" Fine Wilf 1965 DOI American Mathematical Society Theorem 3
"Fine and Wilf" almost periodicity stability irrational translation approximate period Lipschitz Diophantine curvature quantitative estimates real
~~~
