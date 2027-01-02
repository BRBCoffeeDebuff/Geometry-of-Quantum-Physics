# 78L · Can a finite optical controller handle receivers with a convex region of silence?

1 January 2027 UTC · [Source d1817c7f](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/d1817c7fe4f01bc2befcb78a3a2c17b3b712bada) · [Plan](../RESEARCH_PLAN.md)

## Comparison

The finite-grid attack on [78K](privaterows.md) uses a receiver responding to many tiny isolated regions. Keep the same seven settings, $a,b,h$, and private optics but give each port a finite independent list of allowed auxiliary rows. Require that for fixed common causes and local random tape the set of local waveforms giving no report is convex over the reals (or its complement is convex). Analyze sharp and noisy energy thresholds, arbitrary unequal gains, and which physical responses this excludes. Try a coordinate-slice or parallel-body bound including adversarial rounding. Separately test replacing convexity by bounded numbers of switches along individual coordinate lines. Can either premise be certified from finitely many checks? State explicitly what the required calibration would and would not establish.

## Prior check

* [Davenport, On a Principle of Lipschitz, p. 180, conditions I–II and theorem](https://people.math.sc.edu/thornef/math788g/davenport-lemma.pdf#page=2), J. London Math. Soc. (1951), bounds lattice counts versus volume by projection sums for regions and projections with bounded slice counts. [Larson, introduction](https://arxiv.org/pdf/1508.06414#page=1), [J. Funct. Anal.](https://doi.org/10.1016/j.jfa.2016.02.022) with [corrigendum](https://doi.org/10.1016/j.jfa.2020.108574), treats inner parallel sets. Here elementary cube enlargements suffice if the argument works. These geometric ingredients are prior.
* [Voráček and Hein, §§4–5](https://arxiv.org/abs/2207.07209), ICLR (2023), address the failure of smoothing in finite arithmetic and construct a sound scheme. [Delattre et al., Theorem 2](https://arxiv.org/pdf/2504.02412#page=5), preprint, use local Lipschitz regularity. Our aim is an error bound for discontinuous convex decisions under errors that may change with the grid point, allowing unrelated response thresholds at each port. [Chen et al., abstract](https://arxiv.org/abs/2410.17958), preprint, study testing convexity versus distributional distance to convexity using a membership oracle. That access differs from testing real counters with hidden states.
* [78E](sixdials-protocol.md) covers quadrature for threshold events in independent coordinates. [78K](privaterows-protocol.md) screens parity and continuous shifts. Checked related lattice, optical calibration, quantization and function-testing literature via open copies and indexes. No priority inference.

## Predeclared checks

Use a unit ball in eight real coordinates. Try 8,192 equally spaced midpoint values per coordinate in $[-1,1]$, rejecting proposals outside the ball before sending any control. Use independent streams per port and a fixed maximum of 1,024 proposals each. Keep any exhaustion as a fault in the scheduled denominator. Require the actual auxiliary coefficient vector to stay in the ball and within .00025 per real coordinate of the selected center in **auxiliary** units. Errors may vary across points and ports. Retain conditional independence. Apply the same optics to the single-photon reference. Use a conservative probability lower bound including calibration bias.

Retain 8,192 launches and the .005 adverse allowance per side. Compute a new upper binomial cutoff for the changed physical version, size .001 plus .001 calibration risk, require .95 power. Count this as one additional prospective decision. Test exact low-resolution counts, a finite generator, complex propagation, near-boundary switches, a broken nonconvex detector and the effect of a hidden calibration state. Arithmetic to $10^{-8}$, samples to six standard errors, seed 78012. Other resolutions are diagnostic.

## Search log

~~~text
site:arxiv.org discretized randomized smoothing obfuscated finite precision attacks certificate exact discrete uniform noise continuous shifts classifiers quantization floating point
site:arxiv.org uniform ball randomized smoothing deterministic certification discrete noise pixel bounded number intervals coordinate threshold surfaces
site:arxiv.org lattice points discrepancy Davenport lemma number intervals projections coordinate lines finite union bound lattice points Lipschitz principle
site:arxiv.org finite bit depth photonics measurement randomized threshold pulse energy sensing photonic interferometer nonlinear detector arbitrary quadratic response on-off monotone
site:arxiv.org sensitivity quantization discontinuous measurement noncontextuality finite precision threshold response optical energy randomized setting hidden variables experimental
site:arxiv.org rounded distributions bounded variation sections tensor grid discrepancy indicator sets finite oscillation along coordinate axes bounded variation integration
site:arxiv.org empirical certify randomized smoothing finite samples arbitrary functions distribution noise total variation lower bound impossible average shift ball sampling L2
site:arxiv.org 2025 exact randomized smoothing finite randomness implementation floating point issues certified robustness discrete approximation
site:arxiv.org 2026 lattice discrete points uniform probability intersect ball coordinate error bound projection monotonicity Davenport lemma discrete geometry
site:arxiv.org quantum contextuality imperfect measurement assumptions continuity finite resolution Kochen Specker calibration null outcome noncontextual optical response
site:arxiv.org lower bound uniform continuity modulus finite sampling monotone bounded variation testing finite precision measurement threshold switching functions
site:arxiv.org photon detector modes detector operator positive kernel temporal coherence classical square law detector integrated quadratic photodetection
"Davenport" "Lipschitz" "intervals" coordinate number of lattice points projections 1951 theorem principle PDF
site:arxiv.org "Davenport" "Lipschitz" o-minimal coordinate lines union of intervals lattice counting Barroero Widmer
site:proceedings.mlr.press "Sound Randomized Smoothing in Floating-Point Arithmetics"
site:arxiv.org iid random eight ball grid quantized randomized lattice points error quadrature via slicing Lipschitz surface projections convex sets
site:arxiv.org 2026 measurement apparatus response finite oscillations independent control quantization sharp discontinuity distribution smoothing bounded variation signals
site:arxiv.org surface area monotonicity convex bodies parallel sets inner outer parallel volume erosion Steiner formula Schneider elementary
site:arxiv.org "inner parallel" volume lower bound surface area convex body perimeter concavity
site:arxiv.org pixelation convex body Hausdorff lattice digital approximation symmetric difference volume resolution convex sets compact
site:arxiv.org learning testing convexity unknown decision set property testing convex bodies distribution active learning detecting nonconvexity sampling continuity
site:arxiv.org "Sound Randomized Smoothing in Floating-Point Arithmetics" ICML 2023 soundness theorem counterexample
~~~
