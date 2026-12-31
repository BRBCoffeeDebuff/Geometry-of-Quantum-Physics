# 64Y · Two dates at a time replace a full spectral calibration

[Index](README.md) · [Prior work and test design](datepairs-protocol.md) · [Program](datepairs.py) · [Data](datepairs-data.csv) · [Trials](datepairs-trials.csv) · [Mesh](datepairs-mesh.csv) · [Curve](datepairs-curve.csv) · [Replay](README.md#replay)

A detector could give the right energy histogram for every launch time by printing random numbers. The way to catch it is to prepare a wave that is a coherent **combination of two possible dates**. The energy pattern now has ripples. Do the printed numbers follow the ripples while the device also identifies a single date?

For eight dates, one receiver can score about **67.68% on both tasks**. It cannot score 90% on both under the stated measurement rules. The underlying tradeoff is [established wave–particle duality](datepairs-protocol.md). Its use here replaces [64X's extensive calibration](guessdate.md) by a finite experiment and makes clear what remains untested.

![Scores available to a joint device and scores of several simulated controls. The separate draws and the hidden flag both breach the same limit.](datepairs.png)

## Keep the same measurement

Use $n$ orthonormal pulse modes $|j\rangle$. In the example they are the delayed copies from [64X](guessdate.md) with flat action on $[1,2]$ and delays $2\pi j$. Use a common normalized positive quadratic measurement with outcomes $y$ reporting a date guess $g(y)$ and a number $\theta(y)$ in radians per date step. For a meter calibrated to $E=J_*\omega$ with spacing $s$, one can use $\theta=sE/J_*$ modulo a turn. Any preassigned phase works for the bound. There is no assumption of a diagonal energy measurement, a continuous clock, or any mechanism for paying energy.

* Send one uniformly random date. Score one if the reported date matches, zero otherwise. Let $P$ be the mean.
* Choose an unordered pair $i<j$ uniformly. Send $(|i\rangle+e^{i\phi}|j\rangle)/\sqrt2$ with $\phi$ uniformly chosen from four quarter turns. For that same device's report use the score
$$
 q=\frac1n+2\frac{n-1}{n}\cos(\phi+(j-i)\theta(y)).
$$
Call its mean $Q$. The individual score is signed and can exceed one. The ideal mean is in $[0,1]$.

Write $M(dy)$ for the effects on this span and $|v_\theta\rangle=n^{-1/2}\sum_j e^{-ij\theta}|j\rangle$. Averaging the four phases extracts $\Re[e^{-i(j-i)\theta}M_{ij}(dy)]$ from the cross term. Averaging pairs and including the diagonal contribution gives
$$
 P=\frac1n\int\langle g|M(dy)|g\rangle,\qquad
 Q=\frac1n\int\langle v_\theta|M(dy)|v_\theta\rangle .
$$
These identities include arbitrary discrete or continuous outcomes. They remain valid for any real phase assigned to a report, even a deliberately wrong calibration. Use the finite trace measure to take matrix densities when necessary.

## The short geometric proof

The two unit vectors have overlap magnitude $1/\sqrt n$. The sum of their rank-one projections has nonzero eigenvalues $1\pm1/\sqrt n$. Bound the integrand by its largest eigenvalue times the effect trace and use $\int\operatorname{tr}M=n$. Hence
$$
 \boxed{P+Q\le 1+1/\sqrt n}.
$$
The tighter curve follows by splitting measurement amplitudes for $v_\theta$ along $g$ and perpendicular to it. For the perpendicular unit component the integrated response divided by $n$ is at most $1-P$ by positivity and trace. The triangle inequality on the combined amplitudes gives
$$
 \sqrt Q\le \sqrt{P/n}+\sqrt{(1-P)(1-1/n)} .
$$
Interchanging the two directions gives the reverse bound too. This reproduces the familiar angular form of the [prior curve](datepairs-protocol.md). For $Q=.99579593$ it caps $P$ at .170950, almost exactly [64X's .170989](guessdate.md). Here the input to that inference is a phase score assessed on superpositions. Its sampling uncertainty matters, especially near $Q=1$.

**Attainment.** For $k,l=0,\ldots,n-1$ take the analysis matrix
$$
 A_{kl,j}=n^{-1/2} e^{2\pi ilj/n}
 \begin{cases}
 \cos u & j=k,\\
 \sin u/\sqrt{n-1} & j\ne k.
 \end{cases}
$$
The sum over $l$ cancels off-diagonal terms and each column has norm one. Squaring each row amplitude gives a valid joint measurement with $g=k,\theta=2\pi l/n$. Then $P=\cos^2u$ and $Q=(\cos u+\sqrt{n-1}\sin u)^2/n$. At $u=\frac12\arccos(1/\sqrt n)$ the sum is maximal and the scores equal. A classical linear analyzer gives the same normalized intensities. One outcome per input requires a readout law.

## What the proposed test distinguishes

For $n=8$ there are 28 pairs, 112 phased preparations and eight single dates. Apply the fixed scoring rule before taking data. For the bin filter with $B$ uniform bins, the center correction removes the bin phase. Therefore $Q$ is the mean of the entries of the Gram matrix $\operatorname{sinc}(\pi(i-j)/B)$ and $P$ is the success of the chosen time decoder. This uses a conventional wave calculation, independent of the upper bound.

| Response | Expected date score | Expected phase score | Simulated sum |
|---|---:|---:|---:|
| 64 bins then time analyzer | .141968 | .995796 | 1.14117 |
| Separate ideal date and bin draws | 1 | .995796 | 2.00010 |
| Same filter with phase offset $\pi/2$ | .141968 | .000399 | .14033 |
| Detector given the preparation family in secret | 1 | .995796 | 2.00257 |
| Balanced joint analyzer | .676777 | .676777 | 1.34244 |

The separate model applies an ideal date measurement and independently samples the bin marginal on the same specified field. The hidden flag instead switches to the date analyzer for single dates and the bin filter for pairs. The simulations generate the scored marginals, which coincide for these two controls. A single extra bit about the preparation therefore fakes the whole excess. In contrast, a bad phase conversion can hide an informative spectrum. Neither score certifies a physical energy payment.

Run **python3 -B datepairs.py**, seed 64025. Direct complex superposition and midpoint quadrature agree with the analytic scores within $10^{-6}$ at 1,024 cells per bin. All 51 adjustable settings agree with the curve within $10^{-10}$. Computing $\sqrt{1-P}$ from the rounded near-unit endpoint initially introduced a $10^{-8}$ error. The check now uses the input sine directly and verifies $P$ separately.

Use 40,000 independent triggers per family, with the members drawn afresh and interleaved. Do not send the family, time or phase settings to the detector. Verify mode orthogonality, superposition amplitudes, reference phase and pulse overlap, identical apparatus and ancillary inputs, detector dead time and background. Retain invalid, multiple and missed records with zero raw score and bound their effect against an assigned complete output independently. Reject for a sum above $1+1/\sqrt8+.10$ if total adverse bias is at most .02. Since the two score ranges have lengths 1 and 3.5, the false rejection bound is $\exp[-2(40000)(.08)^2/(1+3.5^2)]<1.7\times10^{-17}$ plus calibration risk. Even the flagged and independent means reduced by .02 have miss risk below $e^{-1500}$. This is a test of the common measurement and preparation model only.

We can explain the number by two directions in a vector space. Does observing that number also explain which apparatus produced it?
