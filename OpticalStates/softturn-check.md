# A test using three groups of launches

[Picture](softturn.md) · [Proof](softturn-proof.md) · [Frozen comparison](softturn-protocol.md) · [Code](softturn.py) · [Figure source](softturn_plot.py)

Run in the [optical environment](README.md#replay).

~~~sh
python3 -B OpticalStates/softturn.py
python3 -B OpticalStates/softturn_plot.py
~~~

## Independent checks and retained failures

[Integrator](softturn-data.csv) uses adaptive quadrature in $B/K$ between −60 and 60 with breakpoints at the origin and the changing response. In these cases the absolute omitted tails are negligible even with the speed factor. A separate finite difference acts on the conditional probability angle. The initial three-point derivative produced a squared-speed error of $8.6\,10^{-8}$ at $K=8$ and balance. The five-point stencil with angular step .00012 times distance to the nearer endpoint meets the $10^{-8}$ target for all reported values. This is a numerical check on the chosen domain, not uniform error control as $x$ tends to zero.

[Uniform midpoint integration](softturn-grid.csv) uses the equivalent quantile $B=K\log[\sin(\pi u/K)/\sin(\pi(1-u)/K)]$ with $u$ uniform, obtained by integrating the density. At $K=4,x=.0001$ even 4,096 midpoints miss the speed by **3.05**. A small amount of probability in a tail dominates the sensitivity. We kept this poor approximation. [Independent simulations](softturn-mc.csv) use NumPy seed 451401 with private uniforms following the shift draw. At 200,000 launches, $K=4,x=.5$ gives 12,510 blanks and 12,640 doubles, versus 12,500 expected for each. The reported z scores use the marginal binomial sampling error, not a collection of separate discoveries.

## Instrument and comparison

Choose the splitter angles independently of the prepared source and any local state. Use $a=\pi/6$, $b=\pi/3$, $w=b-a$ and a uniform random angle in $[a,b]$ for a third group. Interleave all three. Calibrate actual phase, delay compensation, spectral overlap, transmission, timing and angular distribution separately. A common source with one photon and up to 1% pairs in the same mode is the conventional target. Each counter has .90 efficiency and independent .0002 dark probability per gate. Predetermine the window and spacing to include recovery. Keep every clocked trial, including missed, delayed and multiple events. Require independent launches and bound residual error from all causes by .002 per normalized mean.

The [complete reference table](softturn-record.csv) uses $P(\text{all silent in a group})=(1-.0002)^j(1-.9t)(1-.9ft)$ for $j$ ports covering fraction $t$ and pair admixture $f$. Use inclusion-exclusion. For a mean-one coherent input use $(1-.0002)^j\exp(-.9t)$. The threshold and bridge rows describe **observed** response laws under their own assumptions, without appending another loss model. Uniform-angle means agree between adaptive integration and a 32-node Gauss rule within $10^{-10}$. These are theoretical means.

|Preparation or observed rule|Change in mean $m$|Mean fraction both or neither|Required average $K$ at least|
|---|---:|---:|---:|
|One photon with the stated detectors|.44991|.100140|3.6865|
|1% pair contamination|.45036|.102939|3.5934|
|Coherent with mean one|.28930|.526617|.2899|
|Optimal bridge with budget 2|.50000|.228374|1.9965|
|Optimal bridge with budget 4|.50000|.114187|3.9930|

**One decision.** For each endpoint average $(1+L-R)/2$ from the two bits. For the randomized group average the indicator that the bits agree. Define
$$
 W=2d(\widehat m_b-\widehat m_a)-d^2-4w^2\widehat e,\qquad d=.45.
$$
For the proposed conditional model with mean budget at most two, (2) and $2du-d^2\le u^2$ imply $\mathbb E W\le0$ before systematic bias. The [reference scores](softturn-score.csv) are at least .089938 over the source mixture interval by affinity. The total bias allowance on $W$ is $.002(4d+4w^2)=.005794$ rounded up. Reject the budgeted local model if $W>.04496908$ with **4,500 launches per group**, 13,500 total. For independent bounded trials the [Hoeffding design](softturn-test.csv) gives each one-sided error below .00750 using the squared-range sum $[2(2d)^2+(4w^2)^2]/4500$. The 3,000-per-group version misses .01. The numerical alternatives above are stress tests only.

The decision excludes a conjunction of conditional independence, bounded sensitivity and the calibration assumptions. A smoother or faster **observed** response alone does not decide those assumptions. A discontinuous threshold or a sufficiently fast conditional response can also pass the score cut. It is unnecessary to invent such a detector to explain a single-photon anticorrelation, already known in quantum optics. This is a proposed apparatus comparison, not evidence of a new physical law.
