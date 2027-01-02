# 80S · How much movement can a single pair of axes require?

1 January 2027 UTC · [Source 0c0c46db](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/0c0c46dbbf63b4565a15788f043181ea76d8ea4b) · [Plan](../RESEARCH_PLAN.md)

## Scope and prior art

The [159-setting test](wedge.md) proved a separation at 90° at an impractical cost. Now allow a single pure input, one fixed first axis with both signs, and **one** last axis. The update is unrestricted apart from the turn cap and hemisphere readout. It can be built for these settings. Find the largest cap one can rule out even with perfect frequencies in this design class, and a useful smaller-cap comparison.

* [Emary, Lambert and Nori, Rep. Prog. Phys. (2014)](https://doi.org/10.1088/0034-4885/77/1/016001), [§1, two-time correlations](https://arxiv.org/pdf/1304.5133#page=3), and [the operational comparisons screened for 80R](wedge-protocol.md) explain why invasiveness must be specified. [Exact No Signaling in Time without Temporal Classicality, July 2026 manuscript, Theorem 1](https://arxiv.org/pdf/2607.14583#page=2) studies marginal equalities. Here the observable is a joint probability for a specific geometric bound on disturbance.
* [Montina, PRL (2012), Eq. (10)](https://arxiv.org/pdf/1206.2961#page=4) gives the qubit cosine density. [Physically Based Rendering, §A.5.3](https://pbr-book.org/4ed/Sampling_Algorithms/Sampling_Multidimensional_Functions) gives the familiar projected-area construction. [Guillén et al., Computer Graphics Forum](https://doi.org/10.1111/cgf.13234), [Fig. 2](https://arxiv.org/pdf/1805.09048#page=2), use related solid-angle geometry. These are standard area and projection calculations.
* Searched spherical caps, radiometry, temporal inequalities, classical measurement simulation and symmetric rearrangement. No precise one-pair optimization for this class surfaced in this limited search. No claim of priority.

## Pre-computation choices

In a branch with reported pole $n$ and last direction $b$, count all old arrows farther than $L$ inside the final positive hemisphere. Their positive answer cannot change. Check both signs and prove sufficiency of the resulting probability intervals for one fixed pair, including the possibility of arbitrary randomization. Optimize the reachable violation over first and last axes, including noncoplanar choices. Test the sharp limiting bound by quadrature and independent optimization. Do not assume the same update works after changing the last setting.

For the primary design use perpendicular axes $n,e$, cap 60°, preparation $s=\sin(30^\circ)e-\cos(30^\circ)n$ and count $++$ on all launches. Use independent total probability bias at most .0005, 240,000 independent launches and reject at 8,520 or fewer positives. Also report 45° with complementary tilt as a secondary design and 55° as a held-out geometry. Compare spherical integration against a direct disk sample and quantum spinors, seed 80019, at least 500,000 unconditional samples and .0025 absolute probability tolerance. Test passive, minimally forced and unconstrained updates. A feasible cap-restricted update decreasing the stated forced fraction refutes it.

## Search log

~~~text
"Kochen-Specker model" finite two settings qubit measurement angular disturbance abrupt sign Lüders classical model bound sequential projective sign sphere transition cap equal outcome
site:arxiv.org "invasiveness" measurements single qubit temporal inequality 2 times Leggett-Garg measurement disturbance classical lower bounds
site:arxiv.org "Kochen-Specker" model single qubit "measurement disturbance" two outcomes response sign ontological epistemic hidden variable geometric bounds and projections 2025
site:arxiv.org lower bound ontic distance transport prepare measure qubit error single joint probability sequential angular sphere hemisphere angles measurement invasiveness
site:arxiv.org "ontological" disturbance qubit temporal "memory" single sequential binary qubit measurement probability experimental inequalities Lüders
site:arxiv.org uniform projected disk sample spherical cap intersection projected area spherical arc ellipse Lambertian radiometry geometric view factor cap analytic solid angle
site:arxiv.org projected hemisphere cap area analytic integration oriented disk spherical cap cosine distribution visible solid angle partial horizon
site:arxiv.org qubit "noninvasive" classical temporal correlations disturbance minimal memory classical simulation angle tradeoff no signaling single shot 2026
site:arxiv.org "Leggett-Garg" qubit measurement angle disturbance joint probability inequality two-time no-signalling correlation detector angular
site:arxiv.org spherical bound temporal memory single qubit "adroit" geometry conditional posterior sign changes angular speed 2026
orthographic projection cosine weighted spherical cap spherical segment irradiance cosine integral hemisphere vector surface area view factor disk radiative transfer sphere Nusselt analogy
site:arxiv.org "cosine-weighted" spherical caps hemisphere integration spherical polygon Arvo solid angle vector irradiance analytic cap
site:arxiv.org rearrangement symmetric decreasing density integral over centered interval Hardy Littlewood symmetric inclusion sphere one dimensional proof Anderson inequality
site:arxiv.org disturbance one temporal two measurement binary qubit sign hidden variable classical device memory 2026 geometry invasiveness joint probability
site:arxiv.org "Kochen Specker model" "measurement" "disturbance" temporal qubit minimum angular displacement single pair probability nearest ontic state hemisphere
~~~
