# 89P · One delay from wrapped phases

[Index](README.md) · [Prior work and test design](wraptime-protocol.md) · [Program](wraptime.py) · [Data](wraptime-data.csv) · [Discrete alphabets](wraptime-alphabet.csv) · [Grid checks](wraptime-grid.csv) · [Controls](wraptime-controls.csv) · [Trials](wraptime-trials.csv) · [Precision](wraptime-budget.csv) · [Replay](README.md#replay)

Two instruments record the same pulse. Their clocks may have started at different times. At twice the frequency, the same delay turns the phase through twice the angle. At high frequencies the dial may go around hundreds of times. Can we check a common delay without guessing those whole turns?

Compare harmonics 2 and 5 with harmonic 7. Multiply the first two phase ratios and compare with the third. A common delay cancels. Repeat over the available sums. **Small average mismatch forces a good common time shift**, even if a few of the angles are completely wrong. This is a quantitative converse to the usual Fourier time-shift rule.

![Angles with many complete turns fit one delay. Forcing a reversed endpoint can spoil an otherwise good fit.](wraptime.png)

A useful failure is to force the final, highest-frequency reading to be exact. Reverse just that one phase out of 521. The forced rule makes an average squared error of 1.996 on a scale from 0 to 4. Using all the data as below gives 0.00768. One mistaken tone stays one mistaken tone.

## A test on a boundary record

For $d\ge2$ nonzero positive harmonics $k\omega_0$, let $z_k$ be the phase of the second complex coefficient divided by the phase of the first, both normalized to unit modulus. Fix the relative phase convention of the instruments. Put

$$
L=\frac{2}{d(d-1)}\sum_{i,j\ge1,\ i+j\le d}|z_i z_j-z_{i+j}|^2,\qquad
F=\min_{\theta}\frac1d\sum_{k=1}^d|z_k-e^{ik\theta}|^2 .
$$

These errors are squared chord lengths on a unit circle. No setup requires assigning a real-valued phase lift. The fit has one parameter, a time displacement $\theta/\omega_0$ modulo $2\pi/\omega_0$ with a sign depending on the Fourier convention. The two inequalities are

$$
\boxed{\quad L/12\ \le\ F\ \le\ \frac52\frac{d-1}{d+1} L .\quad}
$$

The proof constructs a shift satisfying the upper bound. The constants are sufficient, with no assertion of optimality. If the two mean squares instead use shortest angular distances in radians, the upper factor $5\pi^2/8$ works, since chord length lies between $2/\pi$ times the angular distance and the angular distance itself. Thus the mean **over all triples** controls the fit. A small fraction of large errors is allowed. A small mean does not certify each harmonic.

The [prior-work checkpoint](wraptime-protocol.md) matters here. [Dou, Fan and Zhou, Lemma 4.9 and discussion on p. 12](https://arxiv.org/pdf/2205.01847#page=12), give a maximum-error theorem under an all-triples smallness condition and discuss the challenge of an analogous squared-error bound. Their real lifted matrix estimate underlies [89O](sametone.md). We answer the deterministic wrapped mean-square question for these unweighted harmonics. This does not establish a statistical minimax rate, extend to arbitrary spectral weights or prove priority.

## Why complementary tones solve the missing-sum problem

In a full cyclic list the Fourier transform gives a short proof. Our list stops at $d$. For example the instrument never measured the sum of tones $d$ and 2. Completing the list as though those indices automatically wrap would impose an extra phase relation. We first find the appropriate phase at the join.

Write $m=d+1$, set the auxiliary $z_0=1$, and let $A=d(d-1)L/2$ be the unnormalized measured error. For $1\le i<j\le d$ introduce

$$
r_i=z_i z_{m-i}\quad(1\le i\le d),\qquad
v_{ij}=z_{m-i} z_j \overline{z_{j-i}},\qquad
\mu=d^{-1}\sum_i r_i.
$$

The $r_i$ are the possible phases for the first absent harmonic. The $v_{ij}$ are the implied phases at a wrap. Each is close to two neighboring estimates in a precise aggregate sense,

$$
\sum_{i<j} (|v_{ij}-r_i|^2+|v_{ij}-r_j|^2)=2A .
$$

Indeed the two differences have respective magnitudes $|z_j-z_i z_{j-i}|$ and $|z_{m-i}-z_{m-j}z_{j-i}|$. Each list runs once through the measured pairs. Expanding squares gives the useful exact identity

$$
2A=\sum_i|r_i-\mu|^2+\sum_{i<j}|v_{ij}-\mu|^2
+\sum_{i<j}|v_{ij}-r_i-r_j+\mu|^2 .
$$

To check it, put $a_i=r_i-\mu$. Then $\sum a_i=0$ implies $\sum_{i<j}|a_i+a_j|^2=(d-2)\sum |a_i|^2$. The cross terms on the two sides agree.

Let $c$ be the unit complex number in the direction of $\sum_i r_i+\sum_{i<j}v_{ij}$, arbitrary when that sum is zero. The total squared discrepancy $B$ of all these unit points from $c$ is at most $4A$. Their best unrestricted center is their mean, whose error by the identity is at most $2A$. For $N$ unit points with mean of magnitude $r$, restricting the center to the circle changes $N(1-r^2)$ to $2N(1-r)$, at most twice as large. No individual harmonic is the reference here.

## Complete the circle and take one Fourier transform

Choose any $u$ with $u^m=c$ and put $w_k=z_k u^{-k}$ on the residues $0,\ldots,m-1$. For the full cyclic addition test the squared errors now sum to $A+B$. The terms with zero index vanish. The terms with sum below $m$ give $A$. For sum exactly $m$ the error is $|r_i-c|$. For sum above $m$ the ordered pairs $(m-i,j)$ with $i<j$ give $|v_{ij}-c|$.

Use the normalized Fourier coefficients $\widehat w_a=m^{-1}\sum_k w_k e^{-2\pi i ak/m}$. Parseval gives $\sum_a|\widehat w_a|^2=1$. Expanding the cyclic product and averaging over two independent residues gives

$$
\frac{A+B}{m^2}
=2-2\sum_a|\widehat w_a|^2\operatorname{Re}\widehat w_a .
$$

Take the coefficient with largest **real part**. Its real part is at least this weighted mean, so the squared mean distance from $w$ to that character is at most $(A+B)/m^2$. Untwist by $u$ to get $\theta=\arg u+2\pi a/m$. Remove the zero term and normalize by $d$. The exhibited fit is at most $(A+B)/(dm)\le5A/(dm)$, proving the upper bound.

Conversely, for any $\theta$ each triangle error in length is at most the sum of the three individual distances to that shift. Squaring costs a factor three. Harmonic $k$ occurs $2d-k-1\le2(d-1)$ times, including repeated tones. Divide by the pair count to get $L\le12F$.

The cyclic argument is a standard approximate-character test. The complementary-pair identity is what permits its use on a positive interval with missing higher frequencies. The added index zero is a mathematical identity element. It does not require a direct-current measurement or impose a physical periodicity in frequency.

## Attempts to break the result

Run **python3 -B LocalExchange/wraptime.py** in the [pinned environment](README.md#replay), NumPy seed 89016.

* Exhaustion covered all binary phase sequences at sizes 2 through 9 and all fourth-root phases at sizes 2 through 5, 2,380 profiles counting both scans. Every unnormalized completion identity and Fourier check met its scaled $10^{-9}$ tolerance. In this finite set the largest observed $F/L$ for nonzero loss was 0.664 rounded up. The constructed fit can be worse than the optimum. These data do not determine a sharp constant.
* For small sizes a separate solver evaluates the stationary angles from the unit roots of the derivative polynomial, including all candidates found within $10^{-5}$ of the unit circle. This root search is numerical. An independent uniform Fourier grid bounds the global minimum within $\overline{k^2}(\pi/N)^2$ of the grid result by Taylor's theorem at an optimum, using $N$ equally spaced angles. The stored refinements separate search-grid error from measurement error.
* On the held-out 521 tones, $z_k=\exp(i\pi(k/d)^2)$ gives adjacent-only loss $0.0000484$ versus full $0.40232$. The best squared fit lies between 0.1216346 and 0.1216355. As $d$ grows the adjacent readings approach perfection. Allowing an isolated middle tone to be missing hides its entire reversal. Excluding triples after seeing their errors compromises the guarantee.
* For $z_d=-1$ and all other entries one, the measured loss is $8/d$. Forcing $e^{id\theta}=-1$ gives squared error $2-2/d$ because $\sum_{k=1}^{d-1}\cos(k\theta)=0$. The completion rule can ignore this single outlier at large $d$.
* A different delay chosen afresh on every launch passes every internal triple. The result describes one repeatable pair of records or one complete simultaneous reading. It cannot establish a fixed time origin between launches.

## One measurement design

For two stable optical records, calibrate a complex response at every nonzero tone against a common local reference. Compare their phases by normalized ratios. A balanced two-path test whose two unit amplitudes implement $z_i z_j$ and $z_{i+j}$ has dark fraction $|z_i z_j-z_{i+j}|^2/4$. Implementing the product requires calibrated phase addition or synthesis from measured data. An ordinary intensity meter alone cannot recover the three phases. Uniformly sample ordered triples by drawing two distinct integers from 1 through $d$, calling the smaller $i$ and the larger $k$, and using $j=k-i$. Both orders of the draw yield the same test. The mean dark fraction $p$ gives $F\le10p$. This certifies proximity. Computing the exhibited shift still uses the phase record.

In a simulated noisy example with 521 tones the dark probability is 0.0016221. The measured fraction in 524,288 simulated binary draws is 0.0016689 with sampling standard error 0.0000556. Take a separate prospective test with 1,497,867 independent launches. Require a fixed operating point, one preselected comparison, independently validated total bias at most 0.00025 in probability including missing outputs, visibility, transfer phases and low-amplitude tones. One-sided Hoeffding sampling error is at most 0.001 at 95% coverage. A recorded rate at most 0.001 bounds the root mean square chord error by 0.15 and rules out a discrepancy above that level. Scores can also be computed directly from quadrature measurements with their own noise analysis. Counting the same trace repeatedly would not supply independent launches.

**Decision.** The familiar time-shift rule immediately predicts perfect closure. The geometric argument gives a robust converse for complete harmonics without lifting phases or assuming a worst-case tolerance. A fit to a displacement is meaningful for a holographic record of relative phases with known magnitudes. It says nothing about unsampled frequencies, absolute propagation time, the path taken through space or the amount deposited. The comparison assumes the normalized harmonics and a clock. It does not identify energy with the generator.
