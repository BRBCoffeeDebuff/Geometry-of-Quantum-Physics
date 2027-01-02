# 84K · Which two meters actually share the action, with any fixed number of competing branches?

2 January 2027 UTC · [Source 889d756e](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/889d756ea6a45c855fcf33c55a4dfc8cc3ebb3c5) · [Plan](../RESEARCH_PLAN.md)

## Closest results before a many-port extension

Use the [preceding screen](twolow-protocol.md), especially [Shekhovtsov Eq. (60)](https://proceedings.mlr.press/v202/shekhovtsov23a/shekhovtsov23a.pdf#page=16), the [binary theorem](../PhaseRouting/FollowUp/edge.md) and [binary crossing proof](../PhaseRouting/FollowUp/boundary.md). The missing claim concerns observed output populations when all other nearby levels are still present. We need an estimate uniform in the spacings above the ground pair. Never identify the measured labels by sorting the input.

* [Jansen, Ruskai and Seiler](https://doi.org/10.1063/1.2798382), [Theorem 3](https://arxiv.org/pdf/quant-ph/0603175#page=4), permit degeneracies within a separated block. We need the suppression of low-block derivatives as the links shut off. A bare inverse minimum-gap bound on the full star loses that information.
* [Jakovčević Stor, Slapničar and Barlow](https://doi.org/10.1016/j.laa.2013.10.007), [discussion following Eq. (3)](https://arxiv.org/pdf/1302.7203#page=3), give arrowhead interlacing, standard matrix theory. [Extension of the Morris–Shore transformation](https://doi.org/10.1088/1361-6455/ac8d3f), [Eq. (19)](https://arxiv.org/pdf/2206.03783#page=4), considers extra couplings under a double adiabatic condition. Our scaled final pair can be strongly nonadiabatic. Selected papers, citation and topic searches only. No priority inference.

## Design

Use the real star and $d_i=X_i/(X_i+p_i)$, fixed positive gains, $m\ge3$, equal links $.40\sin^r(\pi s)/\sqrt m$, $r=2$ and control $r=1$. The cap is largest port at most .75. Report which two largest deposits both reach .20 within the cap. Report incomplete cases and three above .20 separately. Test whether each pair has leading mass proportional to $p_i p_j T^{-2r/(2r+1)}$ with the binary profile constant and a common integral over the first score. Check 60/30/10, held-out 50/25/15/10 and a zero last link. Quantify at 128, 512 and 2,048 for the nominal case. Compare with ordinary coherent evolution, ideal counts and a delay-free sorting rule. Include unconditional rates.

Use fresh scrambled simplex quadrature with at least 4,096 inputs at each nominal duration, nested prefixes, plus an independent adaptive ODE comparison and halved time step. Target below .002 absolute error in the checked populations and $10^{-9}$ norm error. Retain any failure. Classify by output populations only. Freeze $k_*$ at midpoints of the certified intervals for central estimates, propagate the endpoint uncertainty separately. No finite duration accuracy is presumed from an asymptotic. No photon conversion rule assumed.

## Search log

~~~text
site:arxiv.org "gap" adiabatic theorem degenerate subspace upper bound Jansen Ruskai Seiler theorem 3
site:arxiv.org arrowhead matrix eigenvalue gaps diagonal interlacing repeated eigenvalue secular equation arrowhead symmetric lowest
site:arxiv.org adiabatic theorem switching asymptotic closing gap endpoint multistate nearly degeneracy populations Wilczek Zee
site:arxiv.org generalized Morris Shore weak degeneracy multi-state time dependent approximation Vitanov 2023 near-degenerate gaps dark states
site:arxiv.org Demkov Osherov adiabatic vanishing coupling finite time corrections transitions bands nearly-degenerate "parallel" multistate Landau Zener
"multilevel" "vanishing coupling" detuning "Yatsenko" turn-off nearly degenerate power law loss adiabatic transfer three levels
~~~
