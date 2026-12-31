# 65M · A causal price for sorting frequencies

[Index](README.md) · [Prior work and test design](thresholdlag-protocol.md) · [Program](thresholdlag.py) · [Data](thresholdlag-data.csv) · [Delay](thresholdlag-delay.csv) · [Time propagation](thresholdlag-time.csv) · [Trials](thresholdlag-trials.csv) · [Replay](README.md#replay)

Send two ranges of frequencies into a sorter. Below the dividing frequency, 99% goes left. Above it, 99% goes right. Now send one pulse that grows exponentially and ends abruptly. **How much of it could already have come out when the input stops?**

At most **19.90%** in the model below, with the indicated calibration weights. The remaining 80.10% or more comes later if every exit is counted and the device is lossless. The later arrivals can result entirely from interference inside an ordinary linear filter.

The construction uses the same mathematical surface that describes [smoothing a wave history](depthfilter.md). This time place the logarithms of the fractions reaching each exit along its boundary. The height at one interior point gives a limit on the amount of the pulse that can come out early. How steeply the surface meets its boundary gives a limit on the delay of a narrow band.

![Early fraction from two half-band calibrations. The delay panel assumes the full frequency profile is a step.](thresholdlag.png)

## What fails for the ideal energy meter

In [65L](timeleft.md), a positive deposit of at least $e$ is forbidden below angular frequency $e/A$. Suppose that outcome arose by measuring the intensity of a fixed group of outputs of a causal, stationary linear filter bounded on the **full time axis**. Every amplitude in that group must vanish on $(0,e/A)$. Boundary uniqueness for bounded analytic functions then makes each one zero everywhere. Use a countable basis within each group and take $e=1/n$ in fixed energy units. The probability of any positive deposit vanishes. This is a direct [known obstruction](thresholdlag-protocol.md), including for filters with arbitrary finite added delay.

The extra premise here is a bounded causal extension acting on general time signals, with the label read by output norm. It is much stronger than a positive-frequency quantum measurement. It excludes neither ordinary material thresholds with extra degrees of freedom nor general nonlinear absorption. A positive-frequency pulse cannot be cut off exactly in time. The following experiment uses a full-line complex **envelope** with signed detunings, or two real quadratures. It prices approximate frequency selection in an analogue and does not implement a sharp quantum energy threshold.

## A sharp timing comparison

Take the forward transform with $e^{iwt}$, so a delay $d$ multiplies a spectrum by $e^{iwd}$. Use a linear time-invariant network from rest with one input and a column $F$ of analytic transfers in the upper half-plane, contractive in norm. Divide the outputs into finitely many orthogonal groups $F_j$, allowing any finite or separable internal dimension. Put $p_j(w)=\|F_j(w)\|^2$. Count all ports, so $\sum_j p_j=1$ almost everywhere. The early bound also holds for a subset. Probabilities in the wave analogue are fractions of squared norm.

For $z=x+iy$, $y>0$, use the unit input and its spectral weight
$$
 u(t)=\sqrt{2y}\,e^{(y-ix)t}\mathbf1_{t\le0},\qquad
 P_z(w)=\frac{y}{\pi((w-x)^2+y^2)} .
$$
Causality makes the output up to zero equal to $F(z)u(t)$. For an impulse response, substitute $u(t-s)=u(t)e^{izs}$ for $s\ge0$ and $t\le0$. Equivalently the incoming spectrum is proportional to $1/(w-z)$ and the divided difference $(F(w)-F(z))/(w-z)$ is an upper-half-plane Hardy function, hence its inverse transform lives at nonnegative times. Boundedness controls the tails and analyticity removes the pole.

The early fraction therefore satisfies
$$
 C(z)=\sum_j\|F_j(z)\|^2
 \ \le\ \sum_j \exp\left(\int P_z(w)\log p_j(w)\,dw\right). \tag{1}
$$
Project group $j$ onto the unit vector along its value at $z$ if nonzero. Apply the disk Jensen inequality to that scalar function after mapping $z$ to the origin. The boundary squared modulus of this projection is at most $p_j$. This proves (1), including arbitrarily small $p_j$ by the usual logarithmic limit. The geometric means are at most the arithmetic means, hence their sum is at most one.

**Sharpness.** For any nonzero profiles with integrable logarithms against $dw/(1+w^2)$ and sum one, choose one scalar outer function per group with boundary modulus $\sqrt{p_j}$. For example take the exponential of the harmonic extension of $\frac12\log p_j$ plus $i$ times a harmonic conjugate. This has the desired boundary modulus and satisfies (1) with equality for every $z$. The column is contractive by arithmetic averaging and norm preserving on the boundary. This construction allows unrestricted causal memory.

If only bin averages are available, apply Jensen again separately in each bin, now to the logarithm. At $z=i$ each half has mass $1/2$. Let $l,h$ be the measured fractions reaching the first exit, averaged with the conditional weights on negative and positive detunings respectively. For two groups,
$$
 \boxed{C(i)\le\sqrt{lh}+\sqrt{(1-l)(1-h)}.} \tag{2}
$$
This is the ordinary overlap of two vectors of square-root probabilities. Piecewise constant profiles attain it. It concerns the **early fraction summed over both exits**. A measurement of the exit alone does not give $C$.

## The same surface gives a delay

At a regular real detuning $x$ define $\tau=\operatorname{Im}\langle F(x),F'(x)\rangle$ with the first argument conjugated. This is the intensity-weighted sum of phase slopes, including all output directions. It is the narrow-packet mean excess time in this convention. Assume a smooth boundary expansion for $F$ there and positive $C^2$ group probabilities nearby, with integrable logarithms as above. At small $y$, $C(x+iy)=1-2y\tau+o(y)$. For each term on the right of (1), subtract its value $p_j(x)$, divide by $y$ and take the limit. The result is
$$
 \frac{p_j(x)}{\pi}\operatorname{PV}\int
 \frac{\log p_j(w)-\log p_j(x)}{(w-x)^2}\,dw .
$$
Indeed the linear term cancels on a symmetric interval and the Taylor remainder is bounded after division by the squared distance. The rest follows by dominated convergence. Summing cancels the linear term pointwise because the probabilities sum to one. Thus
$$
 \boxed{\tau(x)\ge\frac1{2\pi}\int_{\mathbb R}
 \frac{D(p(x)\Vert p(w))}{(w-x)^2}\,dw,\qquad
 D(p\Vert q)=\sum_j p_j\log(p_j/q_j).} \tag{3}
$$
The numerator is relative entropy in natural units, nonnegative by the log inequality. The integral has units of time for angular frequencies. The scalar outer choices attain equality when regular there. This is the grouped version of the [local Dirichlet integral and weighted delay formulas](thresholdlag-protocol.md). An individual exit may have a negative phase slope. Dropping the others from (3) is unjustified.

### Worked sorter

Write $p=.99$, $q=1-p$, $c=\log(p/q)/(2\pi)$. Use the logarithm with argument between zero and $\pi$ and detuning in fixed units. The causal transfers are
$$
 F(z)=(\sqrt p\, e^{ic\log z},\sqrt q\, e^{-ic\log z}).
$$
The intensities are $(p,q)$ on the positive half and $(q,p)$ on the negative half. At $i$ the squared norm is $2\sqrt{pq}=.19899749$. At $x=1$ the weighted delay is $(p-q)c=.7167093$, also obtained from (3) by integration over the opposite half. This last number needs the **step profiles**. Two measured half averages alone give (2). Adding .7 of common delay keeps the intensities, increases the delay by .7 and multiplies $C(i)$ by $e^{-1.4}$.

Remove both phases while keeping those intensities. The resulting real transfers give early fraction $.75+.5\sqrt{pq}=.799749$. To see this, write $B=(1+iw)/(1-iw)=e^{i\theta}$. With $z=i$ the incident norm is uniform in $\theta$. Multiplying the incident spectrum by $B^n$ gives a waveform supported before cutoff for $n\le0$ and after cutoff for $n\ge1$, by cancellation of the pole at $i$. This is an orthonormal basis. For real transfers the squared Fourier weights of positive and negative indices agree and the zero index has weight $(\sqrt p+\sqrt q)^2/2$. Half of one plus that weight is early. The control uses future input. Its apparent speed cannot be achieved by the assumed causal network.

## Checks and possible experiment

Run **python3 -B thresholdlag.py**, seed 65013. Projecting the actual complex transfer onto 262,144 Fourier modes gives .198998 in the first case and .599998 for the held-out .90/.10 pair, against .600000 exactly. The delayed cases converge more slowly, with error below .0007. A separate [direct inverse transform](thresholdlag-time.csv) on a time window of 1,024 units at 1,024 samples per unit gives .198724, .049094 and .799743 for the three primary devices. The table varies duration and sample rate separately. Phase differentiation and independent quadrature in the [delay check](thresholdlag-delay.csv) agree for the first device within $5\times10^{-10}$. Mesh errors do not include sample uncertainty.

Independently randomize detunings according to the two conditional Lorentzian laws and measure the exit. Use the growing pulse in a third family and measure energy before cutoff at **both** exits. A one-excitation linear network gives the same probabilities as normalized classical intensities. Check reference planes, common flight time, pulse shape, bandwidth, hidden ports, initial storage, switching, power gain and detector recovery. Finite laboratory bandwidth and duration have to be included in the error budget. For a unit input approximation with $L^2$ error $\epsilon$, the error in early squared norm is at most $2\epsilon$ by contraction. Infinite Lorentzian tails are an experimental cost.

Take 100,000 independent triggers per family. Use one primary upper test. Allow .003 total systematic bias and .01 sampling margin per fraction. Count missing or ambiguous calibration records in the direction most favorable to overlap, or widen the intervals to include all assignments. Missing early records count zero. Keep late and multiple events and include their effects in the budget. Maximize (2) over the two observed calibration intervals of radius .013 clipped to $[0,1]$. This is one when the intervals meet and otherwise uses the nearest endpoints, by writing the two vectors as points on a quarter circle. Reject only if measured early fraction exceeds that maximum by more than .013. Three one-sided sampling errors suffice when the ordering is fixed in advance and a reversed order gives no rejection. The sum is at most $3e^{-20}$ plus calibration risk. At the noncausal alternative, even a shift of .026 in each true sorting rate toward equality gives overlap below .373. The early fraction would still exceed .786 on the same favorable confidence event. The miss risk is bounded by the same three one-sided tails with directions reversed.

The [synthetic results](thresholdlag-trials.csv) gave .20100, .04954 and .80014. Only the noncausal control was rejected. This compares implementations of ordinary wave propagation. The boundary geometry simplifies the calculation, including a direct held-out prediction from two intensities. It establishes no cause for an individual detection or for a universal action scale.
