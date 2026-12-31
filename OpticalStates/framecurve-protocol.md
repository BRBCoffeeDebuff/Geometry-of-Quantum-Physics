# 43I · Which space has the measured curvature?

30 December 2026 UTC · [Source 94c2187](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/94c218751f3f6041528b246037021fddaf19d3c0) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Start from [43H §5](lowbands-proof.md) with its real inner product $\Gamma$ and bounded invariant bracket. Does the invariant strength $\rho$ of [43F](repeatline-proof.md) give the sectional curvature in a local space of internal transformations with that metric? How much of this can be tested with one fixed pulse shape? Compare group distance, state overlap and winding explicitly. Ask if the same curvature determines the response to finite operations.

* The bi-invariant curvature formula is standard. [Larotonda and Rey, Remark 3.21](https://arxiv.org/pdf/2511.09699#page=21), manuscript, records the factor $1/4$ in the Riemannian case and discusses Milnor and subsequent work on p. 2. [Fox, Theorems 1.1 and 1.4](https://arxiv.org/pdf/2610.11800#page=2), preprint, treats the sharp bracket bound of a given complex simple algebra. We need to distinguish the observed plane, the algebra generated in [43H](lowbands-proof.md), and possible physical groups.
* [Aniello et al., Eq. (II.38)](https://arxiv.org/pdf/1101.0625#page=10), manuscript version, pull the projective metric back by a unitary action and obtain the generator covariance. [Larrain-Hubach, introduction and §1](https://arxiv.org/pdf/0909.4466#page=1), [published work](https://doi.org/10.1007/s11005-009-0352-1), discusses Freed's curvature for metrics on spaces of whole loops. Neither an orbit of rays nor an entire loop is automatically the internal space defined by the coefficient of a temporal two-point function.
* Compare [Panebianco, Theorems 14 and 16](https://arxiv.org/pdf/2011.10491#page=9) and [43C](twodrives-proof.md) for a specified spin representation. [43G §4](maxpair-proof.md) supplies matched fourth-moment examples. [43H](lowbands-proof.md) supplies a metric algebra, leaving integration and actual control actions to be justified separately. Treat the distribution-to-metric relation as a synthesis, with no priority claim. Searched group curvature, normal coordinates, current algebra, loop metrics and echo diagnostics. Public versions and indexed sources only, incomplete citations in both directions.

## Fixed comparison

1. Use a local group if needed. Check the curvature by an independent expansion of the small triangle distance. Compare to the Hilbert ray distance on a fixed direction and the effect of changing calibration. Try a central quotient or a kernel of the frame action. Keep the time coordinate and spacetime distinct.
2. For a controlled comparison use [43G's matched pair](maxpair-proof.md) with weights A $(1/2,1/2,0)$ and B $(2/3,1/6,1/6)$. On each ring rotate about the two spin axes with angles scaled by the respective square roots. Use the four-drive echo with $X$ a cosine of peak angle 1 and $Y$ uniform at $2\pi\sqrt2$. Count the unconditional blank. Predeclare A's candidate revival and compute B by actual Fourier propagation. Hold out the half angle and unequal frame coordinates. Compare the small-angle response and geodesic triangle by matrix products and eigenphases. Vary resolution, pulse and angle separately, require resolved errors below $10^{-9}$ for finite deterministic checks. Include a wrong one-spin prediction.
3. Design one primary midpoint test with a hard probability bias .02 and one-sided size and miss .01 if the contrast permits. Compare ordinary spin dynamics, additive shifts and a classical rotation. State the cost of the pulse and the need to control the same waveform. Reject any inference to a metric for photon flight.

## Queries

~~~text
1 site:arxiv.org sectional curvature bi-invariant Riemannian metric commutator Lie group geodesic distance one quarter squared norm
2 site:arxiv.org Hilbert Lie algebra integrates Lie group locally exponential Banach Lie group biinvariant metric strong Schue
3 site:arxiv.org OTOC commutator squared sectional curvature complexity geometry Nielsen unitary group curvature Lie group relation
4 measuring curvature Lie algebra commutator loop Loschmidt echo curvature quantum state space sectional bi-invariant metric QFT currents
5 site:arxiv.org current algebra Kac Moody current current four point functions conformal curvature Lie group WZW curvature OPE structure constants sectional
6 site:arxiv.org distance fourth order curvature Riemannian expansion squared distance normal coordinates curvature tensor parallel transport
7 site:arxiv.org quantum geometric tensor Fubini Study generator covariance group manifold coherent states pullback metric variance
8 site:arxiv.org positive energy projective representation loop group vacuum covariance energy metric geometry sectional curvatures Kähler metric Sobolev H half
9 site:arxiv.org "bi-invariant metric" "sectional curvature" 1/4 Lie algebra compact group Milnor geodesics
10 site:arxiv.org Hilbert-Lie algebra always integrable simply connected Hilbert Lie group Neeb Banach-Lie Schue
11 site:arxiv.org "curvature" "out-of-time-order" sectional curvature unitary group complexity geodesics commutator operator scrambling
12 site:arxiv.org biinvariant metrics Lie group logarithm quotient sectional curvature distance compact Lie groups group commutator lengths
13 site:arxiv.org loop groups Sobolev norm H 1/2 sectional curvature Freed based loops metric Kahler
14 site:arxiv.org "enlargeable" centerless Banach Lie algebra center discrete adjoint Ado Neeb Lie groups local BCH
15 site:arxiv.org "bi-invariant" sectional curvature Milnor biinvariant sectional curvature commutator norm U(n) geometry unitary group
16 site:arxiv.org loop group adjoint action smeared current spectral theorem Cartan fixed axis rotations energy coherent chiral vacuum mode
17 site:arxiv.org Lie group adjoint action correlation function cos operator spectral characteristic function curvature echo pulse generator calibration commutator squared
~~~
