# 79Z · Can two finite windows expose the old label?

1 January 2027 UTC · [Source a877b74c](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/a877b74c1005f4e96fb3da5bf21eb35e7ca6ff3a) · [Plan](../RESEARCH_PLAN.md)

## Claim and neighbors screened

For the [smooth memory test](polememory.md), take the first probability .25. Demand uniform terminal area and the same unknown reset for both later choices. In a Lambert equal-area chart about the pole, certify that on a disk of radius R the earlier sign has a fixed linear approximation with unit normal, arbitrary intercept and error at most $k|X|^2$, with $kR\le .07$. Test whether the earlier fraction is at least .34 at R or at most .16 at R/4. Try to break the test by removing the error bound.

* [Hulin and Troyanov, American Mathematical Monthly (2003), pp. 1–2 of the author copy](https://sma.epfl.ch/~troyanov/Papers/Monthly2003.pdf) relate small-ball volume to curvature at a point on the surface. See also [Manifold Curvature Descriptors from Hypersurface Integral Invariants, Proposition 4.3](https://arxiv.org/pdf/1804.04808#page=9) attributing this formula, with [journal article](https://www.sciencedirect.com/science/article/pii/S0024379520302585). The center here can miss the boundary, the sign of the displacement is unknown and the bound must hold at fixed radii.
* [Zillinger, Pure and Applied Analysis (2019)](https://doi.org/10.2140/paa.2019.1.543), [Definition 1.1](https://arxiv.org/pdf/1804.11299#page=2), uses ball averages of an advected scalar over many centers and scales. Our last splitter chooses just two concentric caps. Compare the area-preserving sphere twist in [PRL 89, 214101, Eq. (6)](https://arxiv.org/pdf/cond-mat/0206039#page=3). Use a rotated latitude-dependent twist as a control, without invoking chaos.
* [79Y](polememory-protocol.md) covers smooth versus piecewise updates and the earlier measurement literature. The tools here are the ordinary circular segment formula, an equal-area chart and Bernstein's bounded-sum inequality. They require no novelty. No exact two-setting comparison found in the indexed sample. Abstracts, preprints and some search excerpts only, with incomplete forward citations. No priority inference.

## Register before simulation

The comparator is two independent ideal one-excitation launches with lossless binary mixing, or repeated independent classical ranks. Label A jointly has probability $.25p$. The proposed test counts all pairs via $D=1_{AA}-.25\,1_{A_2}$. The preparation resets independently between pairs. The second choice is generated independently after the old map is fixed. Calibrate any errors in the mean to at most $.005p$ and the recorded second A rate to at most $1.01p$. No outcome filtering. Use $R=.08$ and $R/4=.02$, $p=r^2$ in each block with $\lceil8000/p\rceil$ pairs. Reject the certified common memory if the large-window mean is below $.045p$ AND the small-window mean exceeds $-.045p$, with the corresponding p in each block. Budget .01 family error conditional on calibration. No scan over settings. Calibration failure makes the comparison inconclusive.

Use equal-area direct samples and independent integration by slices at fixed horizontal coordinate. Rotated cap normals have vertical component .43 through .55. Hold out a twist by 10,000 times the horizontal coordinate about that axis after rotating the cap normal to $(1,0,1)/\sqrt2$. Check integration on successive refinements, require final change under .001 against each preceding half-size calculation and direct fractions within .006 with at least 300,000 samples. Seed 79026. Simulate grouped unconditional count tests including the worst allowed directional biases and save the two margins. A violating certified rotation or invalid probability budget defeats the proposed constants. An uncertified map passing the independence test identifies the need for calibration.

## Search log

~~~text
site:arxiv.org integral invariants curvature ball local volume intersection C2 surface asymptotic boundary ball area estimate mean curvature
site:arxiv.org smooth boundary half spaces uniform volume fraction small balls offset distance curvature local flatness quantitative limits tubular neighborhood tangent paraboloid reach theorem Federer
site:arxiv.org Lambert azimuthal equal area projection sphere disk transport spherical cap discrepancy probability uniform point distribution theorem
site:arxiv.org multiscale volume fractions balls curvature threshold interface detector local shape estimation volume integral invariants digital geometry integral invariant curvature
site:arxiv.org curvature volume discrepancy two different scale nested disks fraction half area boundary edge smooth function calibration
site:arxiv.org finite smooth measurement update deterministic model sequential quantum measurements fixed memory geometry thresholds probability detector independence qubit
site:arxiv.org "sphere" "area preserving" nonlinear twist mixing probability smooth approximation sectors cap measurements symplectic rearrangements volume preserving disk isotopy
site:arxiv.org sphere classical kicked top twist non linear rotation normalized spin angular momentum invariant chaos map phase space z depending rotation
site:arxiv.org "Bernstein inequality" bounded random variables independent Bernstein variance coefficients 1/3 theorem deviation
site:arxiv.org independence partition smooth transformation two radii scales balls area volume fraction conditional proportions deviation tangent halfspaces geometric measure mixing turbulent length scales
site:arxiv.org geometric mixing scale area preserving transport passive scalar balls curvature length scale mixing lower bounds binary initial component Bressan
site:arxiv.org mixing length scale geometric mixing ball fractions two phase volume distribution every ball mean mixing local density estimate Lipschitz lower bound
"Hulin" "Troyanov" "Mean curvature and asymptotic volume of small balls" theorem pdf volume
"Manifold Curvature Descriptors from Hypersurface Integral Invariants" "spherical" volume continuation theorem applications
site:arxiv.org "Bernstein's inequality" "Lemma" variance bounded variables Boucheron Lugosi Massart sum sqrt 1/3 upper tail independent
site:arxiv.org "Lambert" "equal area" sphere unit disk mapping formula projection sphere cap uniform sampling sphere discrepancy unit ball
site:arxiv.org "kicked top" classical phase space dynamics "twist" rotation chaos diagram simulation angular dependence updated 2026
site:arxiv.org area preserving diffeomorphism sphere mixing multiple scale approximating rearrangements area measure balls nested partitions symplectic maps Moser smooth equal volume
site:arxiv.org density oscillations two scales mixing nested disks local ball fractions lower bound curvature subgraph curvature mixed cells PLIC
site:arxiv.org smooth diffeomorphism classical spin sphere old event prescribed two cap thresholds exact independence latitude strips area preserving symplectic probability constraints
~~~
