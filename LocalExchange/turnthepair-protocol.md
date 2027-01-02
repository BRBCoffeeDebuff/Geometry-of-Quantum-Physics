# 79B · Can one equal-coherence comparison determine every two-mode probability?

1 January 2027 UTC · [Source 298e8aa2](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/298e8aa242e32c1add5f02176ead6d8ceaa6597d) · [Plan](../RESEARCH_PLAN.md)

## Claim and prior work

Fix a measurable event probability on a sphere of two-mode waveforms at one total action, blind to common phase. Take two different rays and the two eigenmodes of their projector difference. Apply [79A's comparison](closepulse.md#one-precise-mixture-test) at every rotation of this fixed shape. Does each nondegenerate separation suffice to force the usual quadratic response? How much of each higher angular variation survives in the normalized mean square difference between the two mixed event probabilities? Compare the strongest individual separation in this family with earlier constructions.

* [Caves, Fuchs, Manne and Renes, §IV, Eqs. 4.9–4.13](https://arxiv.org/pdf/quant-ph/0306179#page=6), [Foundations of Physics](https://doi.org/10.1023/B:FOOP.0000019581.00318.a5), give the rotation criterion and the trine theorem for frame functions. The odd part of the half-distance test is expected to reduce to a trine. Take their harmonic method as prior. [A generalization of Gleason's frame function](https://arxiv.org/abs/2001.06738), 2020 preprint, treats other frame hypotheses.
* [26R](../Fields/chords-proof.md) uses equal midpoints, [26S](../Fields/square-proof.md) already studies signed four-point differences with **fair** coins and optimizes rotating squares. Two heights miss a harmonic. [43Y](../OpticalStates/threepoints-proof.md) uses trines within a kernel comparison. [64P](fourphases.md) varies the input amplitude. Here the two ensembles have unequal weights chosen by the positive part of the projector difference, lie on a single great circle and use one fixed action. The weight is determined in [Winter's construction](https://arxiv.org/pdf/1507.07775#page=2), published [2016](https://doi.org/10.1007/s00220-016-2609-8).
* Searches covered the original results and later restricted Gleason, harmonic analysis, stability, operational equivalence and functional equation literature. Indexed papers and accessible texts only. I found no exact optimization for this one-parameter family. No priority claim.

## Tests before computation

The classical model permits any Borel event probability in [0,1] with a fixed response and no dependence on the recipe beyond the selected input pulse. Standard quantum theory gives $\operatorname{Tr}(EP)$ for a common effect. No path symmetry of the reader. Account separately for equality on every rotation, almost every rotation, one real great circle, a finite set and noisy equality. Try unmeasured point changes, calibrated nonlinear probabilities, the two degenerate distances and a single great-circle counterexample. Distinguish determining a mean from determining a measurement update. Do not claim a unique Born probability without specifying endpoint data.

Use normalized rotation averages of the squared **actual list probability difference**, and normalize the response by its mean square non-affine part. Try to prove positivity of the sharp lower bound at each interior distance, then maximize that bound. A numerical optimum must be labeled provisional without a tail bound and global certificate. Compare with the .30923888 square result under the same loss. Cross-check direct rotations and Legendre evaluation at distances .5, $1/\sqrt2$, a small separation and one unplanned distance, including even and odd harmonics through degree 12. Require deterministic integrations within $10^{-9}$ and 100,000 random orientations with seed 79002 within .025 in the unnormalized squared signal for bounded inputs. Test regularization by averaging for possible point defects. Estimate statistical feasibility for a specified deviation using actual binary events, separately from simulated angular quadrature. No new prospective laboratory decision.

## Search log

~~~text
site:arxiv.org Gleason theorem qubit restricted rotations orbit POVM spherical harmonics trine Caves Fuchs Schack frame functions 2004
site:arxiv.org harmonic analysis sphere fixed quadrilateral averages qubit Born rule noncontextuality one preparation equivalence rotations effects Gleason
site:arxiv.org Gleason type theorems two dimensional fixed angle qubit POVM equal weighted symmetry spherical harmonics functional equations
site:arxiv.org quantum probabilities noncontextual mixtures single operational equivalence qubit orbit Werner 2026 Gleason spherical harmonics preparation
site:arxiv.org frame function rotations points on sphere sums constant finite configuration spherical harmonics design discrepancy Pompeiu theorem
site:arxiv.org approximate Gleason qubit frame functions stability POVMs spherical harmonics explicit quantitative constants robust Born rule
qubit Gleason fixed POVM rotations noisy frame function robust stability spherical harmonics trine finite angle orbit qubit 2025 2026
site:arxiv.org mathematical physics frame function single orbit fixed great circle qubit continuity equality affine Bloch ball ensemble orbital frame
site:arxiv.org generalized probabilistic qubit Gleason harmonic analysis frame function fixed number outcomes regular tetrahedron equal weight povms qubits
single operational equivalence quantum state discrimination Born rule preparation contextuality fixed overlap Winter state mixtures proof qubit affine Bloch sphere
site:arxiv.org restricted Jensen functional equation sphere orthogonally affine functions preserving expected values two mixtures fixed distance proportional difference qubit
site:arxiv.org stable approximate spherical harmonics frame functions quantitative Gleason rigidity dimension 2 averaging invariant rotations stability
"Gleason" "trine" quantitative approximate stability frame functions qubit harmonics rotations Caves Fuchs Manne Renes other configurations 2025
site:arxiv.org statistical test Born rule equal averaged states ensemble invariance rotation orbit mean square error Legendre polynomial qubit noncontextual
site:arxiv.org quantitative approximate frame functions Gleason finitary stability 2026 weighted tuples Legendre polynomials bosonic qubits noise angular configuration
site:arxiv.org Legendre polynomial trines gap sharp frame functions harmonics SO(3) rotations signed configurations stability approximate Gleason law
site:arxiv.org quantitative Gleason theorem stability robust spherical functions probability measures trace norm orthogonal bases arbitrary qubit trine
site:arxiv.org tight frame noise phase retrieval qubit spherical design integrated rotation Legendre harmonics quadrature worst stability
site:arxiv.org linear functional equation other quadratic forms orthogonal Jensen on unit sphere orthonormal vectors f(x+y)/sqrt 2 frame functions 3 dimension restricted domains
site:arxiv.org Born's rule equivalent ensembles preparation invariance Gleason quantum trine non-orthogonal basis Caves Renes theorem restricted probabilities
site:arxiv.org approximate orthogonality additivity unit sphere stability Hyers Ulam restricted orthogonal Jensen functions on sphere normalized arguments
~~~
