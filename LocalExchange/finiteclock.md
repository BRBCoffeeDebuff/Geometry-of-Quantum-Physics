# 75R · A hidden clock can fit every finite list of arm readings

[Index](README.md) · [Prior work and test design](finiteclock-protocol.md) · [Program](finiteclock.py) · [Data](finiteclock-data.csv) · [Spectra](finiteclock-spectrum.csv) · [Between stops](finiteclock-between.csv) · [Pulse](finiteclock-pulse.csv) · [Limits](finiteclock-limits.csv) · [Trials](finiteclock-trials.csv) · [Replay](README.md#replay)

You watch a signal move between two arms. You can choose when to stop it and examine it as carefully as you like. With only a finite list of times, **one steady law with enough hidden modes can copy every visible state on that list exactly**. It can disagree sharply between observations. This holds even if you measure every possible relative phase on fresh launches.

In the example below the fixed apparatus matches all five checkpoints of the [switched wave](thirdclock.md). Halfway to the first checkpoint the fixed device predicts 72.14% in the initial arm and the original wave predicts 85.36%. That new test can reject this particular imitation. A new device designed with all six times in mind could fit them too.

![A fitted constant drive passes five checks but departs between them. The certified cost of more difficult binary schedules approaches a limit for exact data](finiteclock.png)

There is a precise cost. If the closest two stops are $\delta$ seconds apart, a frequency spread of $\pi/\delta$ radians per second always suffices. **No smaller universal constant works**, even if we request only a definite choice of arm at each time. This is a worst-case statement over lists of all finite sizes. It assigns no universal payment to a detector. The conventional Hamiltonian description already produces the imitation.

## What is being priced?

Specify any finite increasing sequence of times, at least two, separated by at least $\delta>0$, and a two-dimensional density matrix at each time. This includes pure states, all mixtures and all physically compatible collections of one-time analyzer means. Prepare once per launch. Choose the interruption independently. No inverse control, access to the partner, measurements linking different times, or intermediate interventions are assumed.

An implementation has a fixed visible tensor factor, an arbitrary partner, an initial state, and a constant joint generator $G$. It runs as $\exp(-iGt)$, with time origin at the first sample. Its cost $\sigma$ is the standard deviation of $G$ in the input state. For randomized implementations take the square root of the mean within-launch variance. The joint evolution and preparation may depend on the declared list, never on which reading is taken in one launch. The result is

$$
 \sup_{\text{finite lists with gaps at least }\delta}\quad
 \inf_{\text{implementations}}\ \delta\sigma=\pi .
$$

One finite-dimensional pure joint implementation per list suffices for the upper bound. The lower bound permits unbounded dimension, mixtures and even a different generator on each launch. In energy units the spread is $\hbar\sigma$ if that conversion is assumed. The mean energy, number of components, degree of locality and labor to program the generator are separate costs.

[Prior work](finiteclock-protocol.md) already gives arbitrarily accurate imitation of finite data using an ideal clock, the compact-support extremum used below and the positive quadrature theorem. We combine them with a finite binary schedule that forces the limiting cost. No claim of priority is needed.

## Upper bound by separating the sample times

Take the normalized real pulse

$$
 f(x)=\sqrt{2/\delta}\cos(\pi x/\delta)\quad (|x|\le\delta/2),\qquad f(x)=0\ \text{otherwise}.
$$

Translates at distinct sample times have disjoint interiors. They are orthogonal. Its unitary Fourier transform gives a probability density $|\hat f(E)|^2$ of angular frequencies. By Parseval its mean is zero by symmetry and second moment is $\|f'\|^2=\pi^2/\delta^2$. The pulse vanishes continuously at its endpoints so its weak first derivative has no point mass. Its characteristic function, the autocorrelation, vanishes at every nonzero sample difference. This is the [Bohman–Papoulis extremal pulse](finiteclock-protocol.md).

An infinite spectrum is unnecessary. Let $D$ count distinct positive time differences. Apply [Bayer and Teichmann, Corollary 2](https://www.wias-berlin.de/people/bayerc/files/tchakaloff.pdf#page=3) on nonnegative frequencies after folding the density about zero. Preserve the integrals of $1,E^2$ and $\cos(Eu)$ for each positive difference $u$. These $D+2$ functions are integrable. At most $D+2$ positive-weight nodes suffice. Split their weights equally between the two signs. The resulting frequency list $E_j$ with weights $p_j$ has at most $2D+4$ entries, the same variance and exactly orthonormal sample vectors

$$
 v(t_i)_j=\sqrt{p_j}\exp(-iE_jt_i).
$$

Choose one purification of each desired state, using disjoint partner labels for different times. These purifications are orthonormal too. An isometry $U$ takes each $v(t_i)$ to the corresponding purification. Enlarge the partner as necessary to extend it on the rest of the spectral space. Now set $G=U\operatorname{diag}(E_j)U^\dagger$, zero on the complement, and start with $Uv(0)$. This is a single fixed generator with the required reductions. A constant shift makes every level nonnegative without changing any state or variance. Classical coherent amplitudes with an unresolved label give the same coherency matrices.

The construction encodes the requested table in the coupling to the hidden modes. It explains why the record can be copied. It gives no principle selecting that coupling or the table. Two different targets at the **same** time are impossible with the same preparation and measurement law.

## Lower bound using just arm labels

Choose integers $m\ge n\ge2$. Require a pair of opposite arms separated by $j\delta/n$ for each $j=n,\ldots,m$. Lay the pairs end to end with gaps $\delta$ between successive pairs. Start each pair on arm zero and end it on arm one. Every sample spacing is at least $\delta$.

Center each generator in its own input state. Let $\phi(t)$ be the mean of the corresponding characteristic functions. This is itself a characteristic function of a centered distribution with variance $\sigma^2$. Orthogonal visible arms force orthogonal joint vectors and therefore $\phi(j\delta/n)=0$ at each specified lag. For mixed inputs use an idle purification. More generally, if each required arm has wrong probability at most $p$ on average, split the inner product into its two arm projections and apply Cauchy–Schwarz on the ensemble. At each of those lags

$$
 |\phi(j\delta/n)|\le\sqrt{p_{\rm start}}+\sqrt{p_{\rm end}}\le2\sqrt p .
$$

To exploit the zeros, use the real weights

$$
 w_l=\sqrt{\frac{2}{m+2}}\sin\frac{(l+1)\pi}{m+2},\quad
 c_j=\sum_{l=0}^{m-j}w_l w_{l+j},\qquad l=0,\ldots,m.
$$

Here $c_0=1$ and $c_1=\cos(\pi/(m+2))$, by the sine addition rule with zero boundary values. Write $\Delta=\delta/n$. Average the nonnegative polynomial $|\sum_l w_l\exp(il(\theta-E\Delta))|^2$ over the centered frequency distribution. The resulting coefficient of order $j$ is $c_j\phi(j\Delta)$, up to the sign convention for $\phi$.

For exact labels this polynomial has degree at most $n-1$. In the noisy case remove the terms of order $n$ through $m$ and add the constant $4\sqrt p\sum_{j=n}^m c_j$ to ensure nonnegativity. By Fejér's inequality the modulus of its first coefficient cannot exceed the constant coefficient times $\cos(\pi/(n+1))$. To see this, factor the polynomial into the squared modulus of a degree $n-1$ polynomial by Fejér–Riesz. Rephase its coefficients to make the first correlation real. The ratio is a Rayleigh quotient of the $n$-site chain with off-diagonals $1/2$. The largest eigenvalue is $\cos(\pi/(n+1))$ by the same sine calculation.

It follows that

$$
 \delta\sigma\ \ge\ n\arccos\left(\min\left\{1,
 \frac{\cos(\pi/(n+1))}{\cos(\pi/(m+2))}
 \left(1+4\sqrt p\sum_{j=n}^m c_j\right)\right\}\right).
$$

Indeed $\mathrm{Re}\,\phi(\Delta)\ge\cos(\sigma\Delta)$ for $\sigma\Delta\le\pi$. The tangent to $\cos\sqrt x$ at $x=\sigma^2\Delta^2$ lies below that function for all $x\ge0$. It is convex up to $\pi^2$ since $\sin u-u\cos u\ge0$ there for $u=\sqrt x$, and the tangent thereafter stays below $-1$. Integrate the tangent inequality. If $\sigma\Delta>\pi$ the result is immediate.

Take $p=0$, $m=n^2$. Expanding the two cosines shows the ratio is $1-\pi^2/(2n^2)+O(n^{-3})$. Hence the right side tends to $\pi$. Together with the upper bound this proves the claim without requiring any one infinite experiment.

**Important failure.** At fixed nonzero error the displayed estimate can collapse as the window grows. This reflects accumulation in the proof. A single clean opposite pair still gives a constraint. The figure plots only this particular use of all the gaps. It does not assert that adding data hurts the best possible inference.

## A four-time challenge

Set $\delta=1$ in clock units. The [preselected design](finiteclock-protocol.md) asks for arms $0,1,0,1$ at times $0,1,2,3.5$. Use the two gaps $1,1.5$, corresponding to $n=2,m=3$. Perfect records force $\sigma\ge1.80911$. An ordinary two-mode rotation at speed $\pi/2$ satisfies the first three readings but gives a half chance of failure at the last. An externally switched wave can rotate forward by a quarter cycle between successive readings, slowing down over the final interval, with maximum speed $\pi/2$.

For $\sigma\le1.8$, at least one wrong-arm probability exceeds .000006. Bound the error in that probability by .000001 per time, including interruption time, misidentification and loss. With this stringent independent calibration, use two million independent launches at each time. Record every timestamp, count missing results as failures, and reject only when all four samples contain zero failures. At least one sample must have failure probability above .000005 under the null. Its probability of zero failures is at most $\exp(-10)<.001$. No search over the four samples is involved. The spectral budget must itself be calibrated for a physical rejection of this model.

The [synthetic trials](finiteclock-trials.csv) at seed 75018 show a serious drawback. Across 20,000 runs perfect records always rejected, one error per ten million launches gave 8,890 rejections, and one per million gave just seven. A relaxed statistical null rejected once. Removing wrong events destroys the test. The exploratory $n=2,m=4$ design tolerates about .000402 wrong probability at the same target spread by including the additional lag 2. The smaller design is a proof demonstration, a poor experimental choice when noise is appreciable.

## Independent numerical tests

The code solves a discrete cosine-moment linear program, independently of the continuous pulse. It tries three frequency spacings on the original five states, the four binary readings, a regular grid and a further schedule containing $\sqrt7$. It verifies orthogonality, exponentiates the joint generator and compares spectral propagation and all reduced matrices. The worst error was below $3\times10^{-11}$. The finest five-stop example used 13 occupied levels and a spread of 11.3581 in the original scaled units. This example deliberately uses much more than the [unit variance budget](rmsclock.md). Grids of frequencies give examples only. Real-space quadrature separately checks the known autocorrelation and second moment. The code checks the lower formula against explicit finite chain eigenvalues.

**Decision.** Arm snapshots alone, without a resource bound or independent intervention, cannot identify the microscopic law. The sharp geometric cost scales inversely with the minimum gap. It still leaves the origin of the generator and the amount transferred in an individual detection unexplained.
