# 44R · Local answers, joint outcomes and a possible test

[Reader version](oneside.md) · [Assumptions](oneside-proof.md) · [Prior work](oneside-protocol.md)

## Independent checks and failed controls

[Azimuthal integration](oneside-data.csv) conditions on the absolute projection $z$ of a shared direction on Alice's axis. Below $z=\sin\theta$ its mean sign product for the two unflipped projections is $(2/\pi)\arcsin[z\cot\theta/\sqrt{1-z^2}]$. Above that cutoff it is the sign of $\cos\theta$. Integrating with density $2z$ and then reversing Bob's sign agrees with $-\cos\theta$ to $10^{-7}$ or better over 181 angles. Uniform weighting gives the linear $2\theta/\pi-1$. The known model is the comparator.

The [simulator](oneside.py) samples the hidden variables and thresholds the projections directly. For each pair we express the second axis in the first axis's local coordinates. The CHSH comparison uses first axes $e_z,e_x$ and second axes $(e_z\pm e_x)/\sqrt2$. The oblique direction is outside that plane. Rows share underlying random draws for numerical comparisons. They are **not** independent experimental blocks or simultaneous predetermined outcomes across setting choices.

* [All four frequencies and both means](oneside-runs.csv) were checked for each setting. With 500,000 draws at 60°, the biased model gives product mean $-.50205$ against $-.5$. The two local means are .00019 and $-.00168$, with individual standard errors about .00141. The uniform control gives $-.33396$. Reversing Bob's sign alone fails even at a match. The 95% run uses the simple half-visibility mixture. Both correct variants pass all cell diagnostics of six standard errors plus .001. Refinements use 5,000, 50,000 and 500,000 draws separately.
* A deliberately forbidden control flips **both** signs when Alice is negative and the dot product exceeds .9. The product is identically unchanged on every draw. At fixed Alice axis, moving Bob from 60° to a match changes Alice's simulated mean from .00019 to one. This is an explicit readout failure. It uses both settings. Marginal tests catch it immediately.
* [Sampled log density](oneside-info.csv) gives $.27807\pm.00102$ bits at the largest size against .278652 from quadrature. [Visibility bounds](oneside-cost.csv) retain the unclipped negative result when the single-system reduction supplies no information. The separate upper curve uses a published local construction as specified in the proof. We have not simulated that construction.

## A single finite decision

For an experimental proposal use independently heralded spin or polarization singlets, two binary projective analyzers and the [44O randomized grid](fewaxes-settings.csv) at $n=8$. Use fresh independent local choices on each herald with a common trial counter assigned before the choices. Preserve the precise independent random directions for scoring only. Locally assign plus to a lone positive hit in the gate and minus otherwise. Retain missing, ambiguous, double and late events as separate flags in the raw record. Store both time series, local choices, herald times and detector recovery flags. Never select pairs by a coincidence cut.

For disagreement indicator $D$ compute $W=K(X\cdot Y)(D-1/2)$ from the private unrounded directions at $r=.98$. A model satisfying the stated factorization at cost at most .05 bits on the actual finite prior must have mean score below $1.0103+1.05(.6932)=1.73816$ by [44O](fewaxes-proof.md). The ideal finite table exceeds 1.774. As in [44O's test](fewaxes-check.md), allow an absolute .002 systematic error in disagreement on either side of the comparison, costing less than .0092 in mean score.

Reject the specified class if the mean exceeds 1.756 in 11 million independent heralded trials. The margin is at least .008. The [Bernstein bounds](oneside-test.csv) at this margin give conditional size and miss below .00388 each. Five million trials fail to certify the desired .01 here. This stringent test is a design calculation. Many real optical setups will fail the .002 requirement. Independently bound angular registration, purity, multipair emission, drift, dark events, dead time, jitter, loss, and all flag assignments before applying its sensitivity claim.

Check unconditional local outcomes, miss and double rates, and local timestamp distributions against remote settings on the full trial list. Predefine time bins and use simultaneous intervals with a familywise error budget across all local diagnostics. Investigate dependence first as timing, source, setting isolation or readout failure. Retain those data. No such experimental timestamps are available here. These checks do not certify the hidden-variable factorization or directly measure setting dependence. The standard prediction agrees with rejection at high fidelity.

## Reproduction

Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Matplotlib 3.10.8, seed 4418. Five CSV files and one figure reproduced byte for byte.

~~~sh
python3 -B -W error OpticalStates/oneside.py
python3 -B OpticalStates/oneside_plot.py
~~~
