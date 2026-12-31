# 67X · How feedback changes the heat test

[Index](README.md) · [Prior work and test design](aiming-protocol.md) · [Program](aiming.py) · [Data](aiming-data.csv) · [Checks](aiming-check.csv) · [Trials](aiming-trials.csv) · [Comparison](aiming-compare.csv) · [Design](aiming-design.csv) · [Replay](README.md#replay)

**A wave can change its aim between pulses. It still has to choose one direction at a time.** In [67W](heatchord.md) we credited it with aiming at one vertex and between two vertices at once. Allowing every physically possible aim, including feedback, gives a sharper test with exactly the same two heat readings. The sufficient count falls from 52,882 to **32,029 blocks of twelve launches**. These are design calculations. They assume stringent independent calibration.

![Two fixed aims and the adaptive bracket compared with the polygon bound, and the effect of energy grid refinement](aiming.png)

## Reading the meters

Use [67V's two-lamp apparatus](twolamps.md). Randomize the phase in steps of 45 degrees after the light has been committed, with equal probabilities. One unit of energy means the energy of a photon at the chosen frequency. A lamp can bring one usable unit into a block. No uncounted supply, shared heat or reuse. Measure both irreversible withdrawals. With certified lower readings $H_A,H_B$ and an upper launch limit of 1.002, score
$$
 W=\left(\frac{\max(H_A,H_B)-1}{1.002}-9.75\right)_+ .
$$
Count a failed audit as zero and keep it in the denominator. Eleven payments of .998 in one lamp earn about .208. Ten such payments earn zero. **Reject the specified wave class if the mean score exceeds .000737 over 32,029 blocks.** That takes 384,348 launches. The conditional false rejection bound is .00099964 and the photon miss bound is .049106. Calibration errors outside the stated model need their own risk allocation. This rule replaces the earlier comparisons for this apparatus. Applying several rules to the same data would need a new analysis.

## Best possible aim

As in 67W write $q$ for the fraction going to A and let $x$ accumulate $q-1/2$ from zero. After 12 launches, the larger possible receipt in units of the launch ceiling is $6+|x|$. If a field is empty use $q=1/2$. The heat score is bounded by $(|x|-3.75)_+$. This comparison allows full energy on every trial even if an actual launch is smaller. It holds on failed audits as well, where the observed score is zero. For an over-limit pulse one can always track its *normalized* fractions on a zero-scoring block.

For tilt $u>0$ define $V_r(x)$ by
$$
 V_0(x)=e^{u(|x|-3.75)_+}-1,\qquad
 V_{r+1}(x)=\max_{0\le\phi\le\pi/8}
 \frac18\sum_{j=0}^7 V_r\left(x+\tfrac12\cos(\phi+j\pi/4)\right).
$$
These functions are even and convex. Translation, averaging and pointwise maximization preserve convexity. Opposite settings give paired shifts $\pm s$. For any convex $f$ the sum $f(x+s)+f(x-s)$ is even and convex in $s$, hence nondecreasing for $s\ge0$. The best visibility is therefore one, attainable with equal coherent arms. Rotation and reflection of the eight directions give the stated angle range.

Backward conditioning allows every earlier setting and outcome to affect the next aim. The independent current angle is essential. Thus $V_{12}(0)$ bounds $\mathbb E(e^{uW}-1)$ conditional on the entire past before a block. For the enlarged single-block comparison the optimum is attainable. Use full launches, prepare the best relative phase for each accumulated $x$, and convert all receipts and both starting reserves to heat with exact readout. Repeatable replenishment of reserves is a separate cost. No assumption of attaining the bound in each block enters the risk estimate.

## Enclosing continuous directions with integers

Sample $J+1$ orientations on $[0,\pi/8]$ including both endpoints and extend by symmetry. This gives a lower bound. For an upper bound expand the radius of each unit vector by $\sec(\pi/(16J))$. The polygon joining expanded points contains the entire unit disk. Each shift is linear in the two coordinates of the aim vector. The expected continuation is convex in those coordinates, so its maximum over the polygon is bounded by the largest vertex value.

Now use a state spacing $1/G$. Round each opposite pair of shift magnitudes inward for the lower bound, outward for the upper. The monotonicity just proved applies to the **exact** convex continuation. At the resulting grid points replace those exact values by the previous lower or upper table. Induction proves both bounds without needing convexity of any rounded table.

* The [code](aiming.py) evaluates cosines at dyadic multiples of $\pi$ using the half-angle formula, integer square roots and directed rounding at scale $10^{17}$. It handles signs by reflection.
* For one grid step $a=u/G<1$ the factor $e^a$ lies between $1+a+a^2/2$ and $1+a+a^2/[2(1-a)]$ by the exponential series. Multiply with directed rounding starting at 3.75, exactly on each grid. Use scale $Q=10^{12}$ for values and round each average in the same direction. The terminal maximum is checked below $2^{59}$, so eight-term sums and rounding fit signed 64-bit integers.
* At $u=1.10,G=2048,J=32$ the excess moment is in **[.000584060666, .000595016839]**. Relative width 1.876% meets the 2% target. Several coarser grids fail. Doubling $G$ gives [.000584507831, .000589980630]. Refining the angular grid alone can slightly worsen the upper bound because of outward rounding. The registered design keeps the original resolution.

## From the bound to a sample size

Use [67W's photon lower score](heatchord.md). On twelve single-photon launches of state $I/2$ with .95 independent absorption, the count at each lamp separately is binomial with success probability .475. For $k=11,12$ set
$$
 y_k=(.998k-1)/1.002-9.75,\qquad
 \Pr(Y=y_k)=2(.998)^{12}\binom{12}{k}(.475)^k(.525)^{12-k}.
$$
Set the remaining mass at zero. The factor $(.998)^{12}$ allows independent vacuum and pair probabilities .001 each. This assumes every clean block passes the energy checks, full recovery and at least .998 heat per successful photon. No credit is required on other blocks. No photon count is used in computing the observed score.

Let $L$ upper-bound $Q V_{12}(0)$ and $M$ upper-bound $Q(\mathbb E e^{-vY}-1)$, a negative number. Compute $M$ with rational arithmetic using the reciprocal of the degree-22 positive exponential sum as an upper bound for $e^{-v y_k}$, then round up. Since $\log(1+b)\le b$, iteration and exponential Markov bounds give rates of at least
$$
 r_0=uc-L/Q,\qquad r_1=-vc-M/Q .
$$
On $B$ blocks the two error bounds are $e^{-B r_0}$ and $e^{-B r_1}$. Require $Br_0\ge6.908$, $Br_1\ge2.996$. The [design table](aiming-design.csv) keeps the best cutoff and photon tilt for each registered wave tilt. The full deterministic search is in the program. The selected $u=1.10,v=.74,c=.000737$ give rates .000215683161 and .000094095696. The sufficient count is 3.11 times smaller than the 99,556 complete-run benchmark at equal risk targets. Neither count is a minimum.

## Challenges and decision

[Direct angular search](aiming-check.csv) at five states near the kink stays in the one-step brackets. [Independent convolution](aiming-compare.csv) gives .000563992 aligned, .000565805 halfway, and .000764829 with the old envelope. Both specified fixed aims fall below the adaptive lower bound. No assertion about every fixed aim is needed. A current setting leak lets the source focus perfectly, giving $e^{2.25u}-1=10.8817$.

[Simulation](aiming-trials.csv) uses 500,000 independent blocks, seed 67024. It applies a policy from the inner table to actual complex fields and separately tracks the rounded state used to choose the aim. The physical excess moment estimate .0006202 has standard error .0000341. Its point estimate exceeds the upper bound by less than one standard error. Rounded-policy and fixed-direction checks agree within two standard errors. Sampling cannot resolve the bracket. The integer inequalities supply that precision.

**Decision.** Retain the calculation for experimental planning. The simpler polygon explains the mechanism better. Neither method derives the energy of one photon, the absorption law or the cost of reset. The improvement concerns a calibrated test of divisible local supply. A powered detector could use a weak field just to trigger a payment.
