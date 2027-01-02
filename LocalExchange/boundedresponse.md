# 76W · How much response does hidden motion need?

[Index](README.md) · [Prior work and test design](boundedresponse-protocol.md) · [Program](boundedresponse.py) · [Data](boundedresponse-data.csv) · [Flows](boundedresponse-flow.csv) · [Controls](boundedresponse-controls.csv) · [Trials](boundedresponse-trials.csv) · [Replay](README.md#replay)

**A device with a limited response cannot hide as much action as an arbitrarily adjustable one.** Imagine shifting a small amount of the incident action into the old memory, keeping the total and the initial phases fixed. If the final stored action changes by at most three times that adjustment, the hidden root mean square error falls from the [unrestricted ceiling](betweenlines.md) of 40.82% to **at most 27.22% of a bin width** in the interior test below.

![The shaded region shows the two endpoint constraints. A triangular map stays inside while complete reversal leaves it. The upper limit rises as more gain is allowed.](boundedresponse.png)

The blue zigzag is a useful warning. It exactly attains the mathematical bound on a line. A smooth, reversible wave device cannot simply run that map, since it has three different inputs giving the same output and sharp corners. We have a bound for such devices and leave their best possible value open.

## Which preparations enter

Use the classical model of [76V](betweenlines.md). Require the fixed bins of both outputs to agree with ideal exchange throughout the domain, including neighboring preparations. Choose in advance one interior pair of bins of width $w$, with independent uniform actions inside them and independent uniform phases. This requires at least three bins. Do not select cases by the observed outputs.

Fix the total action. The allowed incident interval has length $\ell$ and so does the corresponding stored interval. Normalize each to $[0,1]$, calling the fractions $U,V$. Both are uniform conditional on that total. Indeed the full uniform measure on the chosen cell is preserved and the total is invariant. Continuity pins $V=0$ at $U=0$ and $V=1$ at $U=1$. At either end some input action reaches a grid plane. The neighboring cell lies on the other side of that plane, so the corresponding output must lie on the plane. Conservation fixes the other output. This is why we require neighbors.

Assume the function $U\mapsto V$ at fixed initial angles and total has Lipschitz constant at most $K$ uniformly. The normalization cancels, since both intervals have length $\ell$. Then $K\ge1$ and, writing $a=1/K$,
$$
 a V\ \le\ U\ \le\ 1-a+a V .
$$
The bound below only needs these two constraints and uniform marginals.

## An upper bound from two ends

For $0<s<1$ consider the mass with $V\le s$. Its size is $s$. It includes every $U<a s$ and cannot include any $U>1-a+a s$. To maximize the first moment of $U$ in this mass place the remaining $(1-a)s$ at the largest available $U$. In symbols
$$
 E[U\,1_{V\le s}]
 \le \int_0^{as}u\,du+
 \int_{1-a+(2a-1)s}^{1-a+as}u\,du .
$$
The second interval starts at or above $as$. This is an upper bound even if the best choices at different $s$ cannot be realized together. Integrating over $s$ gives $E[U(1-V)]\le[1+(1-a)^2]/6$. Therefore
$$
 E[(V-U)^2]\le(1-a)^2/3.
$$
In the full cell, the sum of the two within-bin fractions has triangular density $d(t)=\min(t,2-t)$ on $[0,2]$ and $\ell=w d(t)$. Hence $E[\ell^2]=w^2\int_0^2 d(t)^3dt=w^2/2$. The result in action units is
$$
 \boxed{M=E[(z-x)^2]\le \frac{w^2}{6}(1-1/K)^2.}
$$
The result vanishes at unit gain. To hide $90\%$ of the unrestricted mean square ceiling one needs $K\ge1/(1-\sqrt{.9})\approx19.49$.

**Control cost.** In fixed normalized coordinates on the reduced action and relative phase plane, suppose the flow field $F_t$ has derivative norm bounded by $b(t)$ along the required trajectories. Include the entire interaction in this bound and use a regular chart or independently bound chart changes. Grönwall applied to the variational equation gives $K\le\exp(\int b(t)\,dt)$. Reaching the previous example requires this dimensionless integral to be at least 2.97 approximately. For a Hamiltonian flow the derivative involves the second derivatives of the Hamiltonian. This is a sensitivity requirement. It supplies no work bound in joules and sets no clock without an independent rate limit.

## Equality and failures

When $K>2$, join the points $(0,0),(a,1),(1-a,0),(1,1)$ by straight segments. This [familiar interval construction](boundedresponse-protocol.md) maps a uniform input to a uniform output because the three inverse slope magnitudes add to one. Its sublevel sets are exactly the two intervals in the proof. It therefore attains the bound in the relaxed problem with the two endpoint constraints. At $K=2$ the limiting two increasing branches with a jump do the same. For $K\ge3$ the middle slope magnitude $1/(1-2a)$ is at most $K$, so it also attains the bound among continuous scalar maps of that Lipschitz constant. For $2<K<3$ the middle is too steep. For $1<K<2$ the upper intervals cease to be nested. We make no sharpness claim in those cases for the Lipschitz problem.

Could the unknown phases make equality smooth? For $K>2$ equality forces the extremal sets above for almost all thresholds because their losses are nonnegative. Integrating the absolute indicator difference over thresholds forces $V$ to equal the piecewise affine map almost surely, independently of phase. Full support and continuity then force it everywhere on the section. The corners exclude a smooth realization. This does not decide approximation at a fixed gain.

The [controls](boundedresponse-controls.csv) preserve the failed attempts. A reversal without pinned endpoints gives $1/3$ on the section at slope magnitude one. Removing uniform output and simply clipping $3U$ at one still happens to give the claimed bound for three. A stronger control joins $(0,0),(.25,1),(.375,1),(.625,0),(.75,0),(1,1)$. It keeps both pins and gain four but puts atoms on the endpoints. Its error .24479 exceeds .1875.

## Independent checks and a possible test

* [Assignment](boundedresponse-data.csv) divides the two axes into $n$ equal intervals. Round a continuous coupling to cell centers. The constraints can widen by at most $(1+a)/(2n)$ and the squared objective can change by at most $2/n$. A maximum weight matching therefore gives a rigorous upper bound after adding the latter term, since the rounded probabilities multiplied by $n$ are doubly stochastic. The dots in the plot show the raw grid optimum before this correction and averaged over the triangular sum. They can slightly exceed the continuum curve. The grid uses the endpoint constraints alone. For $K=1.5$ and $n=512$ it already gives a section upper bound .03218 below the analytic .03704.
* [Smooth test](boundedresponse-flow.csv) uses a unit-time Hamiltonian $G=\epsilon\sin^2(\pi U)\cos(2\pi P)/(2\pi)$ with phase $P$ in turns, in section units. The generator derivative has Frobenius norm at most $\sqrt7\pi\epsilon$. At $\epsilon=.13$ the certified gain is at most 2.947, the largest sampled derivative about 1.50, and the section error .00313247. The integrated tangent and a refined grid test actual motion on a section. This check does not establish an extremum or calibrate an apparatus.
* [One decision](boundedresponse-trials.csv) uses independent copies and the two random offsets of [76V](betweenlines.md). With $K\le3$ the double flag probability is at most $2/27$. Allow .005 total rate bias. Reject the combined gain, closure, uniformity and fixed-label hypotheses at **371 or more flags out of 4,000**. Exact binomial sampling risk is .000947. At .15 intrinsic probability, even .145 observed gives miss probability below $1.1\times10^{-23}$. Independently qualify the derivative bound, phase and action sampling, neighboring grid response, comparator independence and losses with .001 joint risk. Count missing comparisons adversely for the null. A finite scan alone cannot certify the derivative bound between points. Unverified calibration leaves the experiment conditional.

Run **python3 LocalExchange/boundedresponse.py**, [environment](README.md#replay), seed 76023. Affine identities use piecewise Gaussian quadrature with $10^{-9}$ tolerance. The 20,000 synthetic campaigns per case are separate from the deterministic grids.

The important distinction for a geometric account is that having a shortest displacement and having a bound on how rapidly nearby preparations can separate are different assumptions. The latter might come from a measured interaction or a physical symmetry. Which oscillator interactions can be excluded directly by their structure, without assuming a global derivative calibration?
