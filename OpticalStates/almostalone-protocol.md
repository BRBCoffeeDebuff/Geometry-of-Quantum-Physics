# 53J · What if an isolated output can drift a little?

30 December 2026 UTC · [Source b7ad30c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/b7ad30c4e1213911ca7ec2febd18c08d53c8e787) · [Plan](../RESEARCH_PLAN.md)

## Scope and test set before calculation

Allow Borel measurable probabilities at every determinant-one setting on $m\ge3$ paths. Let the sum over labels of their worst drifts under mixing only the other outputs be $\omega$. Include a uniform miss bound $\ell$ and mean label failure $e$ on the same two controls as in [53I](isolatedport-proof.md). Seek a total variation guarantee tending to zero with $e+\ell+\omega$, uniformly in array size **for this summed error**. Test a hidden tilt repaired only at the calibration settings, and allowing an average drift in place of the worst one. An intermediate target is a sup-norm quadratic approximation in a complex three-space for a bounded ray function with small variation of its summed values over frames. Compare with the ordinary single-excitation law and with normalized classical intensity. Neither predicts a particular value of the instrumental errors.

## Precedents

* [53I](isolatedport-protocol.md) screens complementary-unitary invariance, including Rubin's Thm. 5.6 on context variation, and the exact Gleason theorem. [Moretti and Pastorello, Thm. 10 Eq. 9](https://arxiv.org/pdf/1205.4504#page=7), [published](https://doi.org/10.1007/s00023-012-0220-x), recover the exact quadratic form with spherical harmonics. [Trace integral formulas, Thm. 22 Eqs. 18–19](https://arxiv.org/pdf/1311.1720#page=14), [published](https://doi.org/10.1142/S0219887816500134), give the known inversion on quadratic functions. [Scott, Eq. 40](https://arxiv.org/pdf/quant-ph/0604049#page=8), [published](https://doi.org/10.1088/0305-4470/39/43/009), treats measurement reconstruction using dual frames. The inversion operator is prior.
* The narrower issue is uniform error from approximate frame sums, ordered detector isolation, two imperfect settings and misses, without assuming an underlying positive measurement operator. Searches included approximate Gleason, frame function stability, elementary averaging, angular harmonics and quantitative reconstruction. Indexing of older proceedings and the citation trail were incomplete. A search snippet mentioning an approximate theorem at preprints.org/202511.0555/v1 could not be verified in the accessible text. No priority claim.

## Numerical plan

Check the integral formula against direct quadrature of three different frame ensembles on complex three-space, including nonquadratic functions, sparse errors and loss. Stress a nontrivial calibration repair on seven paths. Use deterministic tolerance $10^{-9}$ and check angular and radial orders separately. Keep any failure of a bound using only an average. Compare a planned upper tolerance .05 in total variation at a summed input error .0001. This is a precision calculation conditional on external error guarantees. No separate hypothesis test on physical data is added to [53I](isolatedport-check.md).

## Queries

~~~text
1 approximate Gleason theorem quantitative stability frame functions uniform almost orthonormal basis robust Born rule epsilon Hyers Ulam generalized frame function
2 site:arxiv.org approximate Gleason theorem almost frame function uniform bound deviation quadratic form stability approximation bounded functions sphere finite precision 2026
3 site:arxiv.org constructive Gleason theorem averaging zonal spherical functions approximate stability frame Cauchy 3 dimensional bounded harmonic
4 site:arxiv.org stability frame functions orthogonal vectors additive Hyers Ulam Gleason quantitative Born rule error complementary measurement defect
5 site:arxiv.org approximate Gleason frame functions almost orthogonality Born stability Gleason measurement probabilities epsilon quantitative construct finite set
6 site:arxiv.org Gleason frame functions proof averaging stabilizer zonal quadratic moment reproducing kernel harmonic 3D context approximation
7 "approximate Gleason" theorem stability frame functions Born rule eps almost probability measures projections Hilbert space explicit bound
8 "stability of Gleason" theorem approximate frame function Bunce Wright approximately additive projections Hilbert epsilon
9 "frame functions" "stability" Gleason function spheres bounded approximate Gleason functions Ulam Horn Tarski 2026 2019
10 site:arxiv.org Gleason averaging proof complex frame function elementary quadratic functions Pitowsky wondergraph finite approximate probabilities quantum outcomes
11 site:arxiv.org Gleason via harmonic analysis frame functions approximate measurability finite probability defect explicit closeness Born probability 2026
12 "Gleason's theorem" averaging proof zonal functions frame stabilizer rotation spherical harmonic explicit reconstruction operator integral Moretti
13 site:arxiv.org quantum Gleason theorem reconstruction formula integrate frame function pure projectors dual frame tight informationally complete Haar tomography d+1
14 site:arxiv.org "frame functions" explicit reconstruction formula Hilbert space operator geometric quantum mechanics Moretti Pastorello inversion map
15 site:arxiv.org "Gleason's theorem" elementary averaging proof probability sphere trigonometric real rotations integrable Borel 2025 2026
16 site:arxiv.org "approximate" "Gleason's theorem" robust measurement noncontextuality frame function error Lebesgue L2 quantitative Born rule tensor Lebesgue
~~~
