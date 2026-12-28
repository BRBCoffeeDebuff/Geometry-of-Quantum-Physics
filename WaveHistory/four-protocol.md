# 27N · Can four rulers give a useful margin?

28 December 2026 UTC · [Source 875b430](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/875b43049e486f7da84d547b1d7c736e2a332d37) · [Three-axis failure](three-test.md)

## What could be different?

Keep a single number-one preparation with loss and a trusted linear quadrature readout at a randomly chosen phase. Look for a **short bounded piecewise linear score on the four axes 0, 45, 90, 135 degrees**. Require a proof on the whole plane, a calibration margin and an implementation using only the chosen projection. Target an explicit example. No claim that four is the minimum in the noisy case.

The [27M screen](three-protocol.md#priority-check) applies directly. The general dual inequality and optimization over phase-space points are known from [Semenov and Klimov, NJP (2022), Eqs. 15–16 and §5.3](https://arxiv.org/pdf/2009.05843#page=10). The odd sign test and alternating [Chen et al. even score, Eq. 2](https://doi.org/10.1103/PhysRevA.110.062408) miss a stationary number state. [Kovtoniuk et al., PRA 109 (2024), §IV](https://doi.org/10.1103/PhysRevA.109.053710) give tight inequalities for unbalanced detection. [Kovtoniuk et al., PRA 105 (2022), Fig. 4](https://doi.org/10.1103/PhysRevA.105.063722) combine balanced and unbalanced detection in a correlation test. Our comparison concerns a single balanced quadrature and no partner. Piecewise affine maxima on polyhedral cells and linear programming are standard. These additional searches did not locate this specific four-axis comparison with explicit errors. Access was limited to indexed material, available texts and citation leads. Two narrowly filtered searches returned no results. No priority claim.

## Design fixed before tests

1. Use the 27M setting and independent launch, tag, loss, linearity, angle and error budgets, changing only the available axes and score. For $h(|x|)$ piecewise linear from zero through finitely many knots and constant thereafter, try bounding the classical average by intersections of pairs of knot lines. Check the unbounded cells, origin, ties and any missing asymptotic maxima. Aim for a short table or a single geometric shape. Start with the 27M tent. If needed search the theoretical 95% quantum law by linear optimization on equally spaced knots out to four vacuum RMS units with spacings 1, 0.5, 0.25 and 0.125, scores in $[0,1]$. Prefer a coarse or simplified rule if its gap survives. Keep this design search separate from the one synthetic decision.
2. Freeze one choice in the repository before generating random readings. Bound angular errors even for unbounded hidden radii, both signs of readout error and missing data. Calculate the ordinary oscillator prediction, power, a loss threshold, and performance at held-out 0.5, 0.7, 0.8, 0.9 and 1. If no design suffices, preserve that result. Compare to the continuous angle and three-direction tests.
3. Check means with numerical quadrature and an analytic formula, tolerance $10^{-8}$. Refine a two-dimensional search independently of the proof. Include a saturating classical distribution, setting leakage and adverse orientation. Use seed 271400, 300,000 independent launches per illustration, $1/e$ tag probability and no selection on the reading. Use a single 99% one-sided test and a sufficient count at 95% power at 0.95 survival. Primary errors 0.01 in field, 0.001 radian independently per axis and 0.0015 exceptional probability. No optimization on simulated data. These tests are conditional proposals. Retire score optimization after this comparison and return to the physical construction of a state and measurement.

## Additional queries

~~~text
m2968  four angles homodyne nonclassicality single photon "four" quadratures classical phase space inequalities Wigner Fock state 2026
m2969  "four quadratures" Wigner function positive probability distribution impossibility negativity finite phase quadrature homodyne one photon
m2970  single photon Wigner negativity "four" balanced homodyne phases lower bounds quadratures model classical test discrete phases optimal Semenov Klimov 2026
m2971  four setting continuous quadrature "classical" Fock state harmonic oscillator comparison Wigner positivity "precession" four angles inequalities 45 degrees
m2972  few angles rotated quadratures positive marginals classical finite homodyne "piecewise linear" test nonclassicality dual linear programming Fock state
m2973  Wigner negativity classicality test "homodyne" discrete quadratures positive phase space density optimum test bounded angle noise robustness single photon number state
m2974  "nonclassicality" "homodyne" "linear programming" generalized Wigner functions hidden variable tomography phase laser single-photon inequality optimization 2026
m2975  site:arxiv.org discrete finite homodyne nonclassicality "Semenov" phase space classical simulation duality Wigner negative number state few settings
m2976  site:arxiv.org "precession" angles generalized "score" nonclassicality absolute phase-space harmonic oscillator Fock state four 2026
m2977  4 positive marginals Wigner distributions impossible four quadratures no positive phase space density positive marginals Wigner rotations
m2978  "four" projections tomographic compatibility Wigner function positivity four directions nonintersecting Fock state marginals classical joint density
m2979  "positive" "marginals" Wigner rotations positive density homodyne single photon phase tomography "Radon" classical constraint Bell
m2980  polyhedral bound finite homodyne "Wigner" classicality inequality dual score piecewise linear quantum oscillator projection four settings positivity
m2981  "classical" "phase space" continuous variables non-contextuality test Bochner linear programs quadrature homodyne data few directions 2026
m2982  quantum tomography maximum violation bounded score finite phase space classical simulation Semenov Klimov subsequent work 2026
m2983  linear program marginal compatibility continuous distributions piecewise linear dual optimal transport independent projection tomography finite readings directions consistency
m2984  classical simulation duality balanced homodyne detection test Wigner negativity coherent joint probability convex optimization finite measurements four cuts Fock state 2026
m2985  optimal projection witness Wigner negativity finite phase homodyne single photon histogram classical phase space triangle inequalities classicality nonclassicality piecewise linear functions
m2986  few-setting "quantumness" measurement precession protocol classical bound position highly excited state Fock 2026 phase-space oscillator
m2987  optimization of nonclassicality inequalities for balanced homodyne detection phase space operator cutoff coherent states probability simulation duality finite 2026
~~~
