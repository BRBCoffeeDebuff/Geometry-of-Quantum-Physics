# 51U · How does the number of possible saved readings change the error?

30 December 2026 UTC · [Source 6f92d60](https://github.com/BRBCoffeeDebuff/Geometry-of-Quantum-Physics/commit/6f92d601df13401725526d2fc30bc9b0c5110857) · [Plan](../RESEARCH_PLAN.md)

## Fixed comparison

In the one-sided periodic problem [51P](clockarc-proof.md), let the classical memory have at most $k$ distinct values, including any tag the readout can pass to the decoder. All other information about the source is discarded before a uniformly rotating list of $m$ equally spaced choices is given. No retained continuous angle, hidden setting or additional timer. Compare $k<m,k=m,k>m$ at large mean $B$. Also bound the finite cost of approximating the full optimum. Test whether the number of records can be ignored if their number is at least the number of answers.

## Closest sources

* [Chiribella, D'Ariano and Schlingemann, Thm 1, Eqs. 5–6](https://arxiv.org/pdf/quant-ph/0702068#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.98.190403), decompose finite-dimensional measurements into a continuous random choice of finite ones. [Derka, Bužek and Ekert](https://doi.org/10.1103/PhysRevLett.80.1571) construct finite estimation measurements. Here the clock can have unbounded dimension and the number of distinguishable saved outputs is fixed.
* [Optimal Quantum Clocks, Eq. 5 and following finite Fourier construction](https://arxiv.org/pdf/quant-ph/9808042#page=2), [PRL](https://doi.org/10.1103/PhysRevLett.82.2207), [van Dam et al.](https://doi.org/10.1088/1751-8113/40/28/S07) and [Berry et al.](https://doi.org/10.1103/PhysRevA.86.053813) give phase estimation methods and Heisenberg scaling for other cost functions. Treat the sine probe, finite phase basis and elementary continuity estimate as prior.
* [51O](clockrate-proof.md) supplies the open-arc construction, [51T](onlyclock-proof.md) the exact equality obstruction. The finite-record scaling and the boundary case of exactly one record per answer are the issues here. Screen covers indexed results only.

## Checks

Primary case $m=2$, $k=1,2,3$. Also try $m=3,7$. Compare explicit nonnegative-order sine probes with exact phase binning, direct quadrature and a different polynomial family. Include a deliberate cost-free encoding of the label as an invalid control. Require integrated error formulas to agree within $10^{-8}$ after refinement. Check if finite Fourier readout can realize the earlier trial upper bounds without storing a continuous angle. Do not confuse a count of possible memory states with a thermodynamic action cost.

## Queries

~~~text
1 optimal quantum phase estimation discrete outcomes count finite resolution Pegg Barnett phase confidence window finite measurement number outcomes mean optical energy quantum estimation phase
2 site:arxiv.org discrete finite number outcomes phase estimation optimal covariant phase measurement Pegg Barnett number phase optimal finite outcomes continuous prior Buzek Derka optimal clocks
3 site:arxiv.org cost finite classical memory post measurement information phase estimation number of measurement outcomes delayed quantum decision clock tradeoff
4 site:arxiv.org phase estimation covariant measurement discretization number of outcomes preserving confidence loss optimization phase quantum metrology 2026
5 site:arxiv.org phase discrimination mean energy constraint two outcome detector binary post measurement information operator sign cosine Toeplitz trace norm sparse records
6 site:arxiv.org optimal finite quantum measurements phase estimation continuous time phase finite-outcome POVMs compact group exact design minimal cardinality Hayashi D'Ariano Braunstein
7 site:arxiv.org one bit clock periodic binary discrimination sign quantum phase estimation coarse grained phase average error energy limit Lipschitz classification anti periodic binary classifier
8 site:arxiv.org finite classical memory optimal clocks time estimation one bit guessing phase discrete alphabet optimal post measurement information binary PAM
9 site:arxiv.org minimax quantum estimation periodic phase mean absolute error average number linear Heisenberg limit sine cosine optimal state interval classification phase threshold continuous prior
10 site:arxiv.org quantum classifier lower bound classification error trace distance quantum speed limit Lipschitz continuous measurement average energy states phase discrimination angular region binary
11 site:arxiv.org quantum phase estimation finite outcomes sign post measurement information bit guess half circle communication memory discretization clock optimum energy quantum random access codes
~~~
