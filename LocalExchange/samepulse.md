# 89U · Do the sources send the same pulse?

[Index](README.md) · [Prior work and test design](samepulse-protocol.md) · [Program](samepulse.py) · [Data](samepulse-data.csv) · [Spectrum](samepulse-spectrum.csv) · [Mesh](samepulse-grid.csv) · [Controls](samepulse-controls.csv) · [Random inputs](samepulse-trials.csv) · [Precision](samepulse-budget.csv) · [Replay](README.md#replay)

Two sources can have the same spectrum while leaving different traces in their surroundings. A tiny frequency-dependent mark in a source can spoil the purity of one photon. Can we still tell if the sources send the same pulse?

**Yes, conditionally.** Prepare the two photons independently, verify that each has equal probabilities on the same consecutive list of frequencies and measure the joint projection of [89T](pairarrival.md). If its true rejection probability is at most one in ten thousand, the average probability of missing the best common pulse mode is at most **1.03 times** that rejection probability. For pure inputs the factor drops to **0.78**. The sources need not be identical.

![A phase bend, an unobserved record and opposite delays give three different limits for the relation between a bad match and a rejection.](samepulse.png)

For example, at 17 tones, weak errors of the same size give a mode mismatch of about 36 parts per million. Opposite delays produce 72 rejections per million. A common phase bend produces 48. A hidden record carried by each source produces 36. These are numerical expectations. Detecting such small probabilities places serious demands on the apparatus.

## Statement

The state of two distinguishable input arms is $\rho\otimes\sigma$ with $\rho_{ii}=\sigma_{ii}=1/d$ on $i=0,\ldots,d-1$. This is the state in the source frame. A further common time shift can be fixed or randomized. Use

$$
|t_\theta\rangle=d^{-1/2}\sum_j e^{ij\theta}|j\rangle,\quad
r=1-\max_\theta\langle t_\theta|(\rho+\sigma)/2|t_\theta\rangle,\quad
\epsilon=1-\operatorname{Tr}\{P(\rho\otimes\sigma)\}.
$$

$P$ projects onto the normalized uniform direction for each fixed sum of the two indices. Thus $r$ is the mean infidelity to one common pulse with an optimized time origin. It uses the two **conditional** input states. If the origin varies, the optimal time translates with it.

For $d\ge2$ and $\epsilon\le10^{-4}$,

$$
r\le1.03\,\epsilon,\qquad r\le0.78\,\epsilon\quad\text{if both inputs are pure}.
$$

The best uniform limiting constants as $\epsilon\downarrow0$ are respectively 1 and $3/4$. The [prior screen](samepulse-protocol.md) distinguishes exact product membership, rank-one Hankel fitting and other coherent-state stability results. The argument below combines two earlier finite estimates for this band. The proof does not require an ensemble interpretation of mixed states.

## Step 1. Represent the unobserved records explicitly

Use unit vectors $x_j,y_j$ in possibly different auxiliary spaces so that $\rho_{ij}=x_j^\dagger x_i/d$, $\sigma_{ij}=y_j^\dagger y_i/d$. Such vectors follow by factoring positive matrices with the given diagonals. Averages and norms on indices use uniform probability, with two indices independent. Write $Q$ for the orthogonal residual after subtracting the mean at fixed index sum. Then

$$
\epsilon=\|Q(x_i\otimes y_j)\|^2 .
$$

This is just the squared rejected amplitude of a purification. Define a convenient distance

$$
F=\min_{\theta,\ \|a\|=\|b\|=1}
\frac{\mathbb E\|x_j-e^{ij\theta}a\|^2+\mathbb E\|y_j-e^{ij\theta}b\|^2}{2}.
$$

For one arm and any slope, the length $m$ of the mean vector after removing the slope is the square root of that arm's mode probability. Its minimized squared distance to a unit vector is $2(1-m)$, which dominates $1-m^2$. Therefore $r\le F$.

## Step 2. Exclude distant solutions

First show $F\le36\epsilon$. Every accepted pair is symmetric under the frequency swap. Thus the antisymmetric probability $(1-\operatorname{Tr}\rho\sigma)/2$ is at most $\epsilon$. Put $M=\mathbb E x_j y_j^\dagger$. Its squared Frobenius norm is $\operatorname{Tr}\rho\sigma$ and its singular values sum to at most one by convexity. Its largest singular value is therefore at least $1-2\epsilon$.

Choose leading unit singular vectors $a,b$ so that $a^\dagger M b$ is real and nonnegative. Set $v_j=a^\dagger x_j$, $w_j=b^\dagger y_j$ and $z_j$ the unit phase of $v_j+w_j$ with any choice at zero. The cost $H$ of replacing both lists by this same scalar phase times $a,b$ satisfies

$$
H=2-\mathbb E|v_j+w_j|\le 2-2\operatorname{Re}\mathbb E v_j\overline{w_j}\le4\epsilon .
$$

Indeed for a positive real part $p$ of $v\bar w$, $|v+w|^2\ge4p\ge4p^2$. Otherwise the inequality is immediate.

The mean squared cost on the tensor product is at most $2H$. To check, let $u=\mathbb E\bar z_j v_j$, $v=\mathbb E\bar z_j w_j$. Their sum is real, so $\operatorname{Re}(uv)\ge\operatorname{Re}u\operatorname{Re}v\ge1-H$. The squared cost is $2-2\operatorname{Re}(uv)$ by independence. Contraction under $Q$ now gives

$$
\epsilon_z=\|Q(z_i z_j)\|^2
\le(\sqrt\epsilon+\sqrt{2H})^2\le15\epsilon .
$$

At sum $s$ with $n_s$ ordered pairs, let $\delta_s$ be one minus the squared modulus of the mean product. Then $\epsilon_z=\sum_s n_s\delta_s/d^2$, while the fourth-moment deficit of [89S](brightlimit.md) is $e=\sum_s n_s^2\delta_s/J_*$. Since $n_s\le d$ and $J_*\ge2d^3/3$, $e\le1.5\epsilon_z\le0.00225$. Apply that proof to get a scalar phase line of squared error at most $0.68e$. Returning to the two lists by the triangle inequality on their direct sum gives

$$
F\le(\sqrt H+\sqrt{0.68e})^2<36\epsilon
$$

for positive $\epsilon$. At zero the same reasoning gives zero.

## Step 3. Separate a phase bend from a hidden record

Now choose an actual minimizing slope for $F$, remove it from both lists and recompute $a,b$ as the directions of their means. This preserves $\epsilon$ because the removed pair phase depends only on the sum. Write $x_i=a+A_i,\ y_j=b+B_j$ in this convention, and $f_x=\mathbb E\|A\|^2$, $f_y=\mathbb E\|B\|^2$, so $f_x+f_y=2F$. The two means are nonzero by Step 2. The exact pair expansion is

$$
Q(x_i\otimes y_j)=Q(A_i\otimes b+a\otimes B_j)+Q(A_i\otimes B_j).
$$

The final term has norm at most $\sqrt{f_x f_y}\le F$. Let $q$ be the squared norm of the first term.

Resolve $A_i$ parallel and perpendicular to $a$, and $B_j$ to $b$. The two perpendicular contributions and the common scalar contribution are mutually orthogonal even after applying $Q$. Each perpendicular array is centered because of the choice of mean direction. For a centered function of one index the squared residual after conditioning on the sum is at least **half** its squared norm. This follows from the eigenvalues $1/[k(k+1)]$ of the conditional-average Gram matrix on nonconstant degrees $k$, proved in [89K](resplit.md). Apply it coordinate by coordinate.

For the scalar components $a^\dagger A_i$ and $b^\dagger B_j$, the same [two-function estimate](resplit.md) gives at least **two thirds** of their total squared distance from separate constants and one common slope. The factor is half the fresh-split mismatch in that note because a difference of two independent copies has twice the conditional variance. Apply the real inequality to both coordinates. For two tones the common slope removes all centered common variation and the opposite slope still has full cost.

How much can disappear into the fitted constants and slope?

* The imaginary means vanish. Differentiation in the common time shift makes the sum of their first moments vanish too. Thus none of the imaginary error is lost.
* The real components are $-\|A_i\|^2/2$ and $-\|B_j\|^2/2$ by unit length. The centered index normalized to unit RMS has maximum modulus at most $\sqrt3$. Even giving each arm its **own** slope removes squared norm at most $(1+3)(f_x/2)^2=f_x^2$ on the first arm and $f_y^2$ on the second. Together these are at most $4F^2$.

Hence $q\ge\lambda(F-2F^2)$ with $\lambda=1$ in general and $\lambda=4/3$ if both inputs are pure, since pure states permit one-dimensional auxiliary spaces. The triangle inequality yields

$$
\sqrt\epsilon\ge \sqrt F\left(\sqrt{\lambda(1-2F)}-\sqrt F\right).
$$

From Step 2, $F\le0.0036$. Inserting this in the bracket first gives $F\le1.15\epsilon$ in both cases. Insert $F\le0.000115$ back into the bracket to get $F\le1.023\epsilon$ in general and $F\le0.765\epsilon$ for pure states. These imply the registered ceilings. As $F$ goes to zero the limiting factor is at most $1/\lambda$.

## Sharp limits and failed extensions

A pure pair with the same small phase $t h_j$ on both arms attains the limiting ratio $3/4$ when $h$ is the centered unit-RMS quadratic in the index, for any fixed $d\ge3$. The best slope stays zero for small $t$ by reflection, the strict maximum at zero and compactness elsewhere. The infidelity is $t^2+o(t^2)$. The leading rejected amplitude is $it Q(h_i+h_j)$, whose squared coefficient is $4/3$ by the degree-two eigenvalue of 89K.

For an exact mixed example take two tones, $\rho=|t_0\rangle\langle t_0|$ and $\sigma=(1-u)\rho+u|t_\pi\rangle\langle t_\pi|$ with $0<u<1$. This time $P$ is the symmetric projector. Both $r$ and $\epsilon$ are $u/2$. The pure coefficient cannot survive arbitrary mixture. At any fixed band size another sharp limit uses $x_j=y_j=(\cos(t l_j),\sin(t l_j))$ with $l$ the centered unit-RMS index. Each arm has mode loss $t^2+o(t^2)$ at the common optimum zero, since the Gram entries are real positive for small $t$. Each of the two orthogonal linear records loses half its squared norm. Their total gives $\epsilon=t^2+o(t^2)$.

* With three tones and the last phase reversed in each arm the ratio is $1.5$ exactly. A local bound cannot simply be extrapolated.
* A geometrically decaying amplitude with ratio 0.82 passes perfectly. At 41 tones its best flat-mode infidelity exceeds 0.75. Equal spectral probabilities matter.
* A jointly emitted anti-diagonal pair can pass perfectly with maximally mixed marginals. Independent dephasing of both arms would yield rejection $1-(2d-1)/d^2$ instead. [89T](pairarrival.md) explains this distinction. Common random clock drift can preserve perfect acceptance with poor pooled marginals. Without a stable conditional preparation we have no common laboratory time estimate.
* If the device accepts each sum with additional weight $n_s/d$ it is the weaker instrument in 89T. Its absolute pass rate on aligned input is only $(2+d^{-2})/3$. A conversion miss cannot automatically be treated as a rejection by $P$.

## Operational cost and independent checks

To implement $P$ one can first separate the total-frequency spaces coherently and test a single normalized mode in each. Equivalently apply a block unitary whose first row in each sum space is uniform, and flag the other output rows. This requires joint processing. A sum-frequency converter with uncontrolled weights or a pair of separate photodiodes is insufficient. Independent verification needs phase-sensitive tests within each block, leakage checks between blocks, source-number and spectral calibrations, deliberately displaced inputs and a bound on correlations. Ordinary quantum mechanics predicts the same response in one trace.

If all 100,000 independent attempts give zero rejection flags, the exact one-sided 99.5% binomial upper limit on the flag probability is $1-0.005^{1/100000}$. Assume the per-trigger flag probability is at least $0.80\epsilon-10^{-5}$. This includes losses in the calibrated efficiency floor, with bad inputs, state dependence, missed gates and residual bias covered by the additional margin. False flags only weaken this upper-limit design. The implied $\epsilon$ is below $0.00007873$, so one may exclude $r\ge0.0000811$ using the registered mixed bound. This design requires every attempt, independent gate recovery and a much tighter calibration than [the simpler contrast experiment](pairarrival.md). No such measurements were made.

Run **python3 -B LocalExchange/samepulse.py** in the [pinned environment](README.md#replay), seed 89021. Explicit density blocks and the vector residual agreed within $10^{-9}$. The script checks the singular-vector construction and normalized eigenvalues, 288 random pairs, programmed families and held-out dimensions 2 and 41. A refined stationary candidate and the sampled maximum are recorded separately. For $M$ phase samples the excess in the minimum is bounded by $\operatorname{Var}(j)(\pi/M)^2$ by differentiating the double sum at the optimum and using $\mathbb E(i-j)^2=2\operatorname{Var}(j)$. For the auxiliary fit fix the best unit vectors and center the indices to obtain the same bound. The limiting examples are proved analytically because tiny deficits can be smaller than the grid allowance.

The same geometry thus prices a phase error and a hidden record differently. It presupposes one photon in each arm, quantum effects and the probability rule. No independent derivation of an individual outcome or action unit has been obtained.
