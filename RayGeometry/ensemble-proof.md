# 34B · One exact average on the outer sphere

[Explanation](ensemble.md) · [Protocol and prior work](ensemble-protocol.md) · [Underlying reconstruction](clock-proof.md)

## 1. Reduction of the calibration assumption

Keep the clock, vacuum and nonexpansion in [34A](clock-proof.md#1-precise-statement), now on the closed ball $\|x\|\le R$ in a separable complex Hilbert label space. $A\ge0$ is self-adjoint, $\ker A=0$. Take a probability distribution on the outer sphere with full support in the **norm topology**, carried by $\operatorname{Dom} A$, with $\int\langle x,Ax\rangle\,d\rho(x)<\infty$. There is no need for a uniform infinite-dimensional distribution. One can even weight a countable dense set of bounded spectral support vectors on the sphere with sufficiently rapidly decreasing positive probabilities.

Suppose the source uses the assigned ray for every chosen input, independent of the choice of sampling scheme. Replace all the separate equalities of 34A by
$$
\int E(x)d\rho(x)=\int C(x)d\rho(x),\qquad
E(x)=\langle\psi_x,H\psi_x\rangle,\quad C(x)=\langle x,Ax\rangle .
$$
Then **the full coherent kernel of 34A follows throughout the ball**. The distance assumption still applies throughout, including unmeasured superpositions.

### Step 1. No cancellation

Put $D=C-E$ and $S_u=e^{-uA}$. On every regular input, [33U Eq. 4](../ActionScale/height-proof.md#3-proof-including-regularity) gives $0\le D(S_u x)\le D(x)$. This is a consequence of the two speed bounds, obtained from nonexpansion. No energy equality has been used. Thus $D$ is nonnegative and integrable on the sampled labels. The equality of averages makes $D=0$ almost surely and hence on a norm-dense set of sphere directions.

### Step 2. Continuity after smoothing

On $\operatorname{Dom} A$ the mean $E$ is continuous for the graph norm $\|x\|+\|Ax\|$. Indeed the clock variances obey $\sigma_x\le\|Ax\|$. For nearby labels use [33U Eq. 3](../ActionScale/height-proof.md#3-proof-including-regularity):
$$
|E(x)-E(y)|\sqrt{1-d^2}\le(\|Ax\|+\|Ay\|)d,\quad d=d(P_x,P_y)\le\|x-y\|.
$$
The wave energy is graph-continuous too. For every fixed $u>0$, $S_u$ maps the norm topology continuously into the graph topology because $\|AS_u\|\le1/(eu)$. Therefore $D(S_u x)=0$ on the entire sphere, by step 1 and continuity. This avoids assuming that an unbounded energy is continuous in the original label norm.

### Step 3. The interior

Take any nonzero $y$ of bounded spectral support with $\|y\|<R$. The norm of $e^{uA}y$ is finite at each $u$ and strictly increases from $\|y\|$ to infinity. A nonzero piece of its spectral measure lies above some positive frequency. At the unique depth with $\|e^{uA}y\|=R$ put $x=e^{uA}y$. Then $y=S_u x$ and $D(y)=0$. Every regular interior input is a graph limit of its bounded spectral truncations. Vacuum is automatic. Apply [34A](clock-proof.md) and extend its kernel to the sphere by continuity. This proof requires no inverse smoothing on arbitrary waveforms.

For frequencies 1 and .0001 the direction $(0,.5)$ reaches the sphere by inverse smoothing through depth 6931.47. Adding .0001 in the high-frequency component reduces the depth to 9.066. The [root calculation](ensemble-depth.csv) illustrates sensitivity, with no appeal to a bounded inverse. An initial loose root bracket overflowed in the norm calculation. Using the depth at which the fast component would reach 2 gives a finite bracket.

## 2. A quantitative but weak guarantee

Suppose $A\le\Lambda I$. On the whole ball $E$ is $2\Lambda R$-Lipschitz by the previous two-state bound along fine partitions of segments. The factor $1/\sqrt{1-d^2}$ tends uniformly to one as the mesh shrinks. $C$ has the same bound, so $D$ is $4\Lambda R$-Lipschitz. If $D(y)\ge\delta>0$ at an interior input, the corresponding outer direction has at least this loss. In a sphere neighborhood of chord radius $\delta/(8\Lambda R)$ the loss is at least $\delta/2$. Multiplying this by the probability mass of that neighborhood gives a lower bound on the average. Without quantitative coverage, full support supplies no numerical guarantee.

For the unit sphere in $\mathbb C^m$ with $A=I$, $C=1$ is constant. Along sphere arcs $D$ is then 2-Lipschitz in angle. Global phase is immaterial by clock covariance. At angle $\theta=\arccos|\langle x,y\rangle|$ from a unit maximizer of deficit $\delta$, the loss is at least $(\delta-2\theta)_+$. A uniformly chosen unit vector has
$$
\Pr(\theta\le t)=\sin^{2m-2}t,
$$
by the standard complex sphere law. Integrate the lower envelope using its level sets:
$$
\bar D\ \ge\int_0^\delta \sin^{2m-2}(t/2)\,dt .
$$
This gives an invertible bound for small enough averages at fixed $m$. For the clipping examples below the numerical inverse permits the full trivial deficit of one. No sharpness is claimed. In the table this column uses the true clipping mean as input to the universal bound.

## 3. A loss almost no random pulse visits

Keep $A=I$. Replace the first component of a label by its Euclidean projection onto the disk of radius $1/\sqrt2$, leaving the others intact. Prepare the ordinary coherent state of the new label. Disk projection is nonexpanding by convexity, commutes with every common phase and leaves zero fixed. The coherent ray chord obeys $\sqrt{1-e^{-\|z-z'\|^2}}\le\|z-z'\|$. The map meets the global distance premise and the positive clock condition. For $T=|x_1|^2$ on the unit sphere its deficit is
$$
D=(T-1/2)_+,\qquad
\Pr(D>0)=2^{1-m},\qquad
\mathbb E D=2^{-m}/m.
$$
Use $\Pr(T>t)=(1-t)^{m-1}$ and integrate the survival function. The loss at $x=e_1$ is always $1/2$. This precludes a dimension-independent guarantee tending to zero with the mean. Sampling only inputs outside this cap would even give exact equality while missing the failure. The missing premise then is support. An expanding coherent map $x\mapsto1.2x$ violates the small-distance bound and allows a negative loss.

## 4. Sampling and independent checks

* [Analytic and quadrature table](ensemble-data.csv) integrates the beta density with relative error below $10^{-10}$ in all six dimensions. [Monte Carlo](ensemble-mc.csv) instead normalizes independent complex Gaussian vectors, with seed 3402001 and nested samples to 262,144. The analytic variance uses $\mathbb E D^2=2(1/2)^{m+1}/[m(m+1)]$. Zero empirical standard error at 32 and 64 modes reflects a missed region, not a precise estimate. [Direct controls](ensemble-control.csv) check contraction, expansion and clock covariance.
* With independent draws and cap probability $p$, $n$ launches all miss it with probability $(1-p)^n$. The number reaching it at least once with probability .99 is $\lceil\log(.01)/\log(1-p)\rceil$. The table reports the real ratio before rounding. A visit need not produce a conclusive noisy energy reading. Conditional on no visit the two sources are identical on all sampled preparations.
* For direct random energy measurements in these two coherent models, conditional energy variance equals the Poisson mean, at most one. The variance of the conditional means is at most .25. The table's sufficient size uses Chebyshev with variance 1.25 and half the predicted gap as tolerance under each prediction, assuming **zero systematic bias**. At $m=8$ it already exceeds two billion launches. This conservative number is neither necessary nor relevant if the bias exceeds half the gap.
* The [targeted test](ensemble-test.csv) instead measures the known affected mode. It addresses the declared clipping alternative only. It would be inappropriate to choose the direction after seeing many anomalous comparisons and reuse the single-test threshold.
