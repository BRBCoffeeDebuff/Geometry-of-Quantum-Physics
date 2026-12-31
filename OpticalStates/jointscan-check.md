# Checks for a joint scan and a finite instrument test

[Picture](jointscan.md) · [Protocol and sources](jointscan-protocol.md) · [Derivation](jointscan-proof.md)

Run from the repository root using the [replay environment](README.md#replay), Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0 and Matplotlib 3.10.8.

~~~sh
OPENBLAS_NUM_THREADS=1 python3 -B OpticalStates/jointscan.py
python3 -B OpticalStates/jointscan_plot.py
~~~

The [calculation](jointscan.py) uses the creation operator expansion of [46B](emptyrow.py). The [plot](jointscan_plot.py) uses only recorded tables. Seed 4605 is for held-out frame examples. There is no sampling noise in these tests.

* [Ranks](jointscan-rank.csv) are 4, 9, 16 and 25 with complex orientations and only 3, 6, 10 and 15 after discarding phases and restoring the isometry. The largest closure error is below $1.3\,10^{-15}$. Numerical rank uses a $10^{-10}$ singular value threshold.
* [Number-basis sums](jointscan-series.csv) separately contract $|jj\rangle\langle kk|$ and $|jk\rangle\langle kj|$ with coherent probes. At cutoff 3, 7, 13, 22 the largest errors against the Gaussian formulas are .00382, $2.09\,10^{-6}$, $9.18\,10^{-13}$ and below $4\,10^{-16}$ respectively. Omitted pair mass is $b^{2(n+1)}$ for cutoff $n$. Coherent terms can have larger error than that mass.
* [Direct integration](jointscan-taps.csv) uses Gauss–Laguerre radii in squared amplitude and an angular grid. At 4 by 8 and 8 by 8 errors remain near .00093. At 8 by 24 they fall below $5.6\,10^{-10}$ and at 36 by 80 below $3\,10^{-16}$. For a direction $v$ the Gaussian integral giving $1+D/Q^2$ is $(1-4r^2 b^2|v_1v_2|^2)^{-1/2}$ for the true scan, by integrating the two rotated real quadratures. For the reflection it is $(1-2rb\Re(\bar v_1 v_2))^{-1}$. Axes, balanced, quarter-cycle and all four frame rows were checked. For the left panel one can use a single direction with the orthogonal output kept quiet.
* [Balanced splitter sums](jointscan-counts.csv) independently generate the probabilities below. Fix the total number of pairs $N$ from the two sources and write $W$ for the real matrix of splitter amplitudes in that sector. Coherence gives the entrywise square of $WW^T$. Independent randomization gives the product of the entrywise squared matrices. Weight by $(1-b^2)^2 b^{2N}$ and the ignored fractions for the two difference ports. Maximum absolute errors at total cutoffs 4, 10, 18 and 25 are .00464, $2.21\,10^{-6}$, $5.55\,10^{-11}$ and below $5\,10^{-15}$. Including the setting 1 checks normalization. All final errors satisfy the $10^{-9}$ target.

## Independent analytic rates

Let $A(r)$ be the probability of quiet in both main arms, ignoring the tap and sum beams. With ideal detectors the [right panel](jointscan-data.csv) displays $A(r)-A(0)$. For stable phases $A(r)=(1-b^2)/(1-b^2r^2)$. To average random phases, let $U$ be the real balanced sum and difference matrix, $S=\mathrm{diag}(1,\sqrt r)$, and $B=SU\,\mathrm{diag}(1,e^{i\phi})U^T S$ for relative phase $\phi$. The unnormalized pair amplitude is proportional to $\exp(b x^T B y)$ in the two sets of modes. Singular value decomposition and geometric summation give
$$
 A(r\mid\phi)=\frac{(1-b^2)^2}{\det(I-b^2BB^\dagger)}=
 \frac{(1-b^2)^2}{(1-b^2r)^2-b^2(1-r)^2\cos^2(\phi/2)}.
$$
Uniform integration gives $A_{\rm rand}(r)=(1-b^2)^{3/2}/[(1-b^2r)\sqrt{1-b^2r^2}]$. A **shared** random pump phase on the two copies reproduces the stable curve, a counterexample to inferring purity without independent preparation. A classical mixture of independent coherent pulses with amplitudes $x,y$ would instead average $\exp[-(1-r)\|x-y\|^2/2]$. It cannot match the specified perfect pair counts with nonzero brightness under independent Poisson counting conditional on those waves. A classical model using correlated detector noise would require a separate calibration.

## One prospective decision

Use same-frequency paired paths with $b=.5$, phase locked or independently randomized. Two main counters and four mixed tap counters report binary outcomes in a fixed gate. Count quiet on both main arms and any tap response, ignoring sums. Count **every launched pair of preparations**, including double blanks and more than one response. For equal efficiency $\eta$ and independent dark probability $h$ per gate the rate is
$$
 (1-h)^2 A(1-\eta+\eta r)-(1-h)^6 A(1-\eta).
$$
For unequal efficiencies within [.94,.96] and $r$ in [.39,.41], the two silence terms are separately bounded by monotonicity, with first argument [.4144,.4454] and second [.04,.06]. Use $0\le h\le .0002$ and add .004 absolute probability error per model. The [bounds](jointscan-test.csv) are [.02865,.04374] and [.07665,.09831] rounded outward. With 8,500 independent launches, at most 511 events rejects the randomized model and at least 512 rejects the stable one **in this two-model decision**. The midpoint is .06019672. Each wrong-direction Hoeffding bound is at most .01 conditional on the calibration envelopes. A rate outside both intervals can signal failure of both descriptions. No model is confirmed by this classification.

Calibrate $b$ from separate pair histograms, phase stability and independence from pump monitoring, tap transmission from swept reference powers, efficiency from an independent calibrated source and dark counts with blocked inputs. Check spectral overlap by independent interference, use spacing beyond recovery and log blank, missed, multiple and out-of-window events. Unbounded drift, correlations or unverified bias invalidate the quoted power. The main threat is a shared phase or a mode mismatch. No thresholds, orientations or other tap powers from the plots enter the decision. No physical data were collected. This tests a preparation description in conventional optics. Finite counts cannot establish the exact null of the theorem.
