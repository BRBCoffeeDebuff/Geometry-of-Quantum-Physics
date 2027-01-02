# 89V · One mean frequency instead of every line strength

[Index](README.md) · [Prior work and test design](onecentroid-protocol.md) · [Program](onecentroid.py) · [Data](onecentroid-data.csv) · [Kernel](onecentroid-kernel.csv) · [Histograms](onecentroid-trials.csv) · [Numerical checks](onecentroid-random.csv) · [Mesh](onecentroid-grid.csv) · [Controls](onecentroid-controls.csv) · [Precision](onecentroid-budget.csv) · [Replay](README.md#replay)

A source sends a photon through a row of equally spaced frequency channels. How closely do we have to check the strength of every line? For the joint measurement of [89T](pairarrival.md), **one extra number suffices** in the regime below. Measure the mean frequency, pooling the two arms equally.

Why is this check necessary? Raise each amplitude by the same factor from one frequency to the next. Every pair with a given total frequency still has exactly the same product of amplitudes. The joint instrument accepts perfectly even if the photons pile up near one end of the band. The mean shifts and exposes the tilt. Tilt the two inputs in opposite directions and the pooled mean returns to the center, but the joint test begins to reject.

![Three spectral slopes are invisible to the same joint projection. The two readings detect different kinds of small errors.](onecentroid.png)

The dotted lines on the left mark mean line numbers. The right panel uses 17 tones and a tilt parameter 0.0003. The blue contribution is one quarter of the squared standardized mean offset. The comparison presumes two independent preparations with a shared timing convention. Neither the absolute carrier frequency nor a relation between energy and frequency is fitted.

## What survives

Use the same $d\ge2$ consecutive frequencies, product state $\rho\otimes\sigma$, normalized sum projector $P$, rejection $\epsilon$ and best common mode infidelity $r$ as in [89U](samepulse.md). Now the line probabilities $p_j=\rho_{jj}$, $q_j=\sigma_{jj}$ can be completely different and may vanish. Set

$$
D=d-1,\quad \ell_j=\frac{j-D/2}{\sqrt{(d^2-1)/12}},\qquad
\mu=\sum_{j=0}^D\ell_j(p_j+q_j)/2,\qquad \zeta=\epsilon+\mu^2 .
$$

For $\zeta\le10^{-6}$,

$$
\boxed{\quad r\le1.01(\epsilon/\lambda+\mu^2/4),\qquad
\lambda=1\ \text{in general},\quad \lambda=4/3\ \text{for two pure states}.\quad}
$$

These are sufficient finite constants. Both leading terms are needed. The theorem removes line-by-line **source strength** calibration. It retains knowledge of the receive modes, their spacing, all available pairs in each sum and the calibrated response within each sum. An empty input line is allowed. An absent receiver line changes the projector. This distinction resolves the apparent conflict with the [missing-line example](intensityfit.md).

The physical idea of the proof is to compare the inputs with a random redistribution at fixed total frequency. Near acceptance says that redistributing has little effect. We must also exclude a spectrum far from flat but nearly unchanged by redistribution. That is where the mean matters.

## 1. From projection to redistribution

Let $U$ be the uniform law on $0,\ldots,D$. For probability laws $a,b$, let $T(a,b)$ denote the distribution of one output index when independently drawing $i,j$ and splitting their sum $s$ uniformly among the $n_s$ allowed ordered pairs. Extend $T$ by bilinearity to signed inputs. Write $V$ for total variation distance.

Let $\delta$ be the total variation between the joint input label law $p_i q_j$ and its uniformly split version. Then

$$
\delta\le\sqrt{\epsilon_{\rm mag}}\le\sqrt\epsilon,\qquad
\epsilon_{\rm mag}=1-\sum_s\frac1{n_s}
\left(\sum_{i+j=s}\sqrt{p_iq_j}\right)^2 .
$$

For each occupied sum let $a_s$ be the inner product between square roots of its conditional law and the uniform split. By Cauchy–Schwarz on the difference times the sum of square roots, conditional variation is at most $\sqrt{1-a_s^2}$. Average over sums and apply concavity of square root. This gives the first inequality. The second follows from the triangle inequality on each sum of purifying vectors in 89U. Replacing all those vectors by their lengths can only raise acceptance. In particular both marginals are within $\delta$ of $T(p,q)$.

## 2. A finite redistribution estimate

Use the distance
$W(p,U)=D^{-1}\sum_{i=0}^{D-1}|\sum_{j\le i}(p_j-U_j)|$.
It is the minimum mean displacement in units of the full band, attained by drawing both quantiles at the same uniform random number. Indeed each edge needs at least the absolute cumulative mismatch to cross it, and the quantile coupling sends mass in only one direction per edge. Write $W(f)$ for the same cumulative norm of a signed difference $f$ of total mass zero. Put

$$
w=\{W(p,U)+W(q,U)\}/2,\qquad
m=\left|\sum_j (j/D-1/2)(p_j+q_j)/2\right|\le|\mu|/2 .
$$

We claim

$$
w\le4\delta+m.
$$

For a fixed second input, increasing the first input by one shifts the output distribution monotonically rightwards. Its mean increases by $1/2$ from symmetry of splitting. Thus each unit input edge yields nonnegative output cumulative differences of total $1/2$. By expansion in edges this gives $W(T(f,a))\le W(f)/2$ for any probability law $a$.

For a uniform second input, more cancellation is available. Let $A_{ik}$ be the drop of output CDF at edge $k$ upon increasing the input from $i$ to $i+1$. For $0\le i,k<D$ the exact matrix is

$$
A_{ik}=\frac1d\min\left\{\frac{k+1}{i+1},\frac{D-k}{D-i}\right\}.
$$

To verify it, average over sums $s=i,\ldots,i+D$. Below $D$ the step drops the CDF by $(k+1)/((s+1)(s+2))$ when $k\le s$. At and above $D$ the drop is $(D-k)/((2D-s)(2D-s+1))$ when $k\ge s-D$. Else the drop vanishes. Telescoping gives the formula.

Every row therefore contains the common part $b_k=\min(k+1,D-k)/(dD)$ of total $B=\sum b_k\ge1/4$. Indeed the numerator sums to $\lfloor d^2/4\rfloor$. Decompose $f=\sum_i F_i(\delta_i-\delta_{i+1})$ using its cumulative sums $F_i$ and point masses $\delta_i$. Since $\sum F_i=-\sum j f_j$, removing the common part gives

$$
W(T(f,U))\le(1/2-B)W(f)+ B|\sum j f_j|/D .
$$

With $a=(p+q)/2$ the identity

$$
T(p,q)-U=\tfrac12 T(p-U,q)+\tfrac12 T(q-U,p)+T(a-U,U)
$$

uses $T(U,U)=U$. Therefore $w\le\delta+(1-B)w+Bm$, proving the claim. In contrast with [positive half-line exchange models](https://arxiv.org/pdf/2104.01302#page=17), the shortening of the allowed split above the band center enters the matrix explicitly.

## 3. Exclude far-away spectra

Couple $p,q$ separately to independent uniform inputs using the two quantile couplings. Denote the actual and uniform sums by $s,t$. The expected value of $|s-t|$ is at most $2Dw$. The two allowed split intervals have variation at most $|s-t|/n_t$. Indeed each endpoint moves by at most the corresponding change of sum, and the larger interval loses at most $|s-t|$ sites from its overlap with the smaller one. The uniform sum has probability $n_t/d^2$, so the chance that $n_t<d/8$ is at most $2/64$ by summing both tails. Thus

$$
\frac{V(p,U)+V(q,U)}2\le\delta+2/64+16w.
$$

In the stated regime $\delta\le0.001$ and $w\le0.0045$. The mean squared distance of the two square-root amplitude vectors from the uniform amplitude is

$$
F_m=2-\frac1{\sqrt d}\sum_i(\sqrt{p_i}+\sqrt{q_i})
\le V(p,U)+V(q,U)<0.21 .
$$

The last inequality uses $(\sqrt a-\sqrt b)^2\le|a-b|$. We only need this rough estimate to enter the range where the next inequality is informative.

## 4. Recover the small-error constants

Allow the purifying arrays $x_j,y_j$ of 89U to have variable lengths $\sqrt{d p_j},\sqrt{d q_j}$. Their mean squared lengths are still one. Keep the earlier notation $F$ for best mean squared distance to a common phase line with separate unit auxiliary vectors $a,b$. Again $r\le F$. We show, whenever $F<1/2$,

$$
F\left(1-2\sqrt\epsilon-\tfrac{\sqrt3}2|\mu|-\tfrac94F\right)
\le\epsilon/\lambda+\mu^2/4. \tag{1}
$$

For clarity, the optimal slope is removed before writing $x_i=a+A_i$, $y_j=b+B_j$. The assumption on $F$ ensures the mean directions are defined. Put $f_x=\mathbb E\|A_i\|^2$, $f_y=\mathbb E\|B_j\|^2$, so $f_x+f_y=2F$. As in [89U, Step 3](samepulse.md), subtract the conditional mean at fixed index sum from $A_i\otimes b+a\otimes B_j$. Its squared residual $q_L$ has $\sqrt{q_L}\le\sqrt\epsilon+F$. The product remainder has norm $\sqrt{f_x f_y}\le F$.

The only change to the lower estimate is the parallel real part,

$$
2\operatorname{Re}(a^\dagger A_j)=\|x_j\|^2-1-\|A_j\|^2 .
$$

The two removed scalar means cost at most $(f_x^2+f_y^2)/4\le F^2$. The common real slope has coefficient along the unit pair $(\ell,\ell)/\sqrt2$ of absolute value at most $(|\mu|+\sqrt3 F)/\sqrt2$, using $|\ell_j|\le\sqrt3$. The imaginary means and pooled imaginary slope still vanish by stationarity. The perpendicular parts are centered. Applying the [same conditional-average eigenvalues](resplit.md) as before gives

$$
q_L\ge\frac\lambda2\left(2F-F^2-\tfrac12(|\mu|+\sqrt3F)^2\right).
$$

Combine with the upper estimate, expand the square and use $\lambda\ge1$ to obtain (1).

First apply (1) to the scalar arrays of lengths alone with $\epsilon_{\rm mag}$ in place of $\epsilon$. Their optimum is at zero slope by the triangle inequality, so the cost is $F_m<0.21$. The bracket exceeds 0.52. It follows that $F_m\le2\zeta$.

Now replace the two original vector arrays by unit vectors in their directions, choosing arbitrary unit vectors at zeros. This is a proof step only. The new pair has rejected norm at most $\sqrt\epsilon+2\sqrt{F_m}$ by the tensor triangle inequality and contraction. Its rejection probability is therefore at most $(1+2\sqrt2)^2\zeta<15\zeta$ for positive $\zeta$. Invoke [89U](samepulse.md), which proved the bound on the auxiliary distance itself, to get cost at most $1.03\cdot15\zeta$ for these unit arrays. Going back to the actual arrays gives

$$
F\le(\sqrt{2}+\sqrt{1.03\cdot15})^2\zeta<29\zeta .
$$

If $\zeta=0$ all distances vanish by the same estimates. Otherwise apply (1) once more to the original arrays. Now the bracket exceeds 0.997. This proves the stated bound. The truncation to small $\zeta$ is a sufficient regime. There is no claim that it is necessary.

## Sharpness and ways to fail

* Take both scalar amplitudes proportional to $\exp(t\ell_j)$. Rejection vanishes identically. The aligned overlap is maximal with zero delay. Expanding the normalization gives $\mu=2t+O(t^3)$ and $r=t^2+O(t^4)$. No smaller limiting factor than $1/4$ for $\mu^2$ can work. At 17 tones and $t=0.7$ the rejection is zero but the common infidelity exceeds 0.30. The theorem cannot be extrapolated that far.
* At zero mean offset the pure quadratic phase and the mixed two-tone examples of [89U](samepulse.md) still force the two leading rejection coefficients. Opposite real tilts keep $\mu=0$ but change acceptance. Checking the midpoint alone also fails.
* The state $d^{-1/2}\sum_i|i,D-i\rangle$ defeats **both** checks if product preparation is dropped. Its rejection and mean offset vanish while each marginal has infidelity $1-1/d$. Unrecorded common drift also prevents assigning a stable laboratory arrival time. Frequency conservation in the analyzer does not justify independence of the sources.

## Measurements, cost and replay

A spectrometer can sample the pooled mean on fresh attempts, selecting an arm fairly before each readout. Count missing outcomes by the worst possible signed displacement within the certified receiver band. A missing fraction $h$ contributes at most $h\max|\ell_j|$ to the absolute budget when replaced by zero. No clipping outside the band is justified. A sum-resolved instrument measuring $P$ and the total index on every attempt could also access the pooled mean, as they commute. The numerical budget uses separate ensembles.

For the registered 17-tone example use 20 million independent projection attempts with zero flags and 100 million separate single-arm readings with central observed mean. Assume flag probability at least $0.8\epsilon-10^{-8}$, and total mean bias including missed events at most $5\cdot10^{-5}$. Denote the two counts by $n,m$ and $R=\max|\ell_j|$. One-sided exact binomial and two-sided Hoeffding limits, each at 0.005, give

$$
\epsilon_{\rm up}=\frac{1-0.005^{1/n}+10^{-8}}{0.8},\qquad
|\mu|_{\rm up}=5\cdot10^{-5}+R\sqrt{2\log(400)/m}.
$$

The joint 99% limits give $\zeta\le7.223\cdot10^{-7}$ and exclude $r\ge4.43\cdot10^{-7}$ under the stated independent-source and instrument model. This is a deliberately demanding hypothetical outcome. With ten times fewer trials these rules no longer certify the regime. The estimate saves source calibration settings, with a high price in sample count, control of loss and reliability of the joint measurement. No actual photon data were used.

Run **python3 -B LocalExchange/onecentroid.py** in the [pinned environment](README.md#replay), seed 89022. The explicit redistribution map and edge formula agree within $10^{-9}$. All 6,375 pairs of four-count histograms through five bins passed the classical bounds. The program compares sum-space convolution with direct residuals of purifications, includes random mixed inputs and sizes up to 127, and uses a separate continuous fit checked against meshes. At $M$ angles the grid excess is at most $(D\pi/M)^2/2$ by bounding the second derivative of the overlap using the maximum frequency difference and Cauchy–Schwarz on the sum of amplitudes. The fitted ratios are diagnostics. Sharpness comes from the limiting examples, independently of grid precision.

In ordinary quantum mechanics the forward prediction remains a projection probability plus an expectation of frequency. The inverse implication explains how two observables can constrain many amplitudes. The argument uses the tensor structure, independent preparation and Born rule. It provides no choice of an actual detector record and no conversion from angular frequency to joules.
