# 62H · When one reading is enough

[Index](README.md) · [Prior work and test design](ceiling-protocol.md) · [Program](ceiling.py) · [Data](ceiling-data.csv) · [Controls](ceiling-tests.csv) · [Random tests](ceiling-random.csv) · [Crossover](ceiling-compare.csv) · [Replay](README.md#replay)

Suppose all frequencies occupied by our starting pulse lie inside a band one unit wide. Count arrivals that lie at least 0.8 units above the starting mean, using the receiver measurement in [62F](spectrum.md). **At most 36% can reach that high band at any one time.** No early reading or wiring diagram is needed. Even a receiver with other levels below the starting mean obeys this limit.

The earlier reading is useful for a different question. If all receiver offsets are nonnegative and only 9% had departed at the specified early delay, the [two-time test](two-times.md) brings the ceiling down to about 22%. Above 18% early departure, the simple 36% ceiling is the tighter of these two tests.

![At a threshold of 0.8 widths, the single-reading and two-reading ceilings cross at 18 percent early departure. Each green point fails a different test.](ceiling.png)

The shaded region passes both necessary inequalities. It does not certify that a Hamiltonian fitting the two times exists.

## A direct application of state distance

Use the time-independent contact and single initial unit vector $e$ from [62F](spectrum.md#a-sharp-bound-for-one-initial-direction). Center $H$ at its initial mean. Assume the full spectral distribution in $e$ is supported in some interval of width at most $W>0$. Let $B$ be the compression to $e^\perp$. Denote its spectral projection onto $[\Delta,\infty)$ by $Q$, extended by zero on $e$. At a chosen time let $\psi=e^{-itH/\hbar}e$ and $b=\|Q\psi\|^2$. The probability counts high arrivals per launch. For $0<\Delta\le W$,
$$
\boxed{b\le 1-(\Delta/W)^2.}
$$
For $\Delta>W$ there is no occupied high component. No positivity of the other offsets is assumed.

**Why occupied width suffices.** Let $P$ project onto the stated spectral interval of $H$. This contains $e$ and every $\psi$. Since $P$ reduces $H$ and commutes with $|e\rangle\langle e|$, it also reduces the compression $B$ on the complement. Thus $Q\psi$ stays inside the same interval subspace. An arbitrary pointer that reads a different observable need not preserve it.

If $b>0$ normalize the high component to $y=Q\psi/\sqrt b$. Then $\langle y,Hy\rangle=\langle y,By\rangle\ge\Delta$ and $\langle\psi,H\psi\rangle=0$. The two states have overlap $\sqrt b$. The difference of their rank-one density matrices has nonzero eigenvalues $\pm\sqrt{1-b}$ when $b<1$. This is the familiar [pure-state trace distance](ceiling-protocol.md). Multiplying by $H$ and tracing on the occupied band bounds the mean difference by $W\sqrt{1-b}$. This proves the claim. If $b=1$ the two states coincide and a positive difference is impossible.

In ordinary wave language the angle between the whole wave and its normalized high component has cosine $\sqrt b$. A bounded generator can change its mean between these rays by at most its width times the sine of that angle. This is the same two-dimensional calculation.

### Tightness and what equality buys

At $0<\Delta<W$ choose
$$
H=\begin{pmatrix}0&\sqrt{W^2-\Delta^2}/2\\
\sqrt{W^2-\Delta^2}/2&\Delta
\end{pmatrix}
$$
starting in the first coordinate. The spectral width is $W$ and $b(t)=[1-(\Delta/W)^2]\sin^2(Wt/2\hbar)$. The ceiling is reached at every odd half-turn in relative phase. At a prescribed shorter time this example need not reach it.

Conversely equality at positive $b$ forces the two eigenvectors of $|y\rangle\langle y|-|\psi\rangle\langle\psi|$ with nonzero eigenvalues to attain the endpoints of the occupied interval in expectation. They must be endpoint eigenvectors of $H$, since an expectation at a spectral endpoint has zero weight away from it. Their span is exactly the plane of $y,\psi$. Inverting the time evolution puts $e$ in the same plane. Since $e\perp y$, every part of $\psi$ outside $e$ lies along $y$ and every departure is high. Its offset equals $\Delta$. Up to phases the effective Hamiltonian on that plane has the displayed form. Other microscopic directions can exist. This conclusion concerns the orbit of the specified launch.

## Which test is worth doing?

Set $r=\Delta/W$ and $s=W\tau/(2\hbar)$. If the receiver has nonnegative offsets, [62G](two-times.md#a-binary-high-band-test) also gives
$$
b\le D_\tau/(D_\tau+r^2\sin^2 s).
$$
This binary bound is strictly tighter than the single-time ceiling for $D_\tau<(1-r^2)\sin^2 s$, with $0<r<1$. At $r=0.8,s=\pi/4$ the crossover is 0.18. The comparison uses the binary inequality alone. Extra information about total departure, time, or other spectral bins can be stronger.

Use the [62G calibration and two fresh groups](two-times-protocol.md) with 100,000 independent launches per group, absolute bias 0.002 and sampling radius 0.008. The following are hypothetical estimates with exact stated calibration ratios.

| Early departure | Late high rate | One-time ceiling | Binary ceiling at the early upper endpoint | Result using late lower endpoint |
|---:|---:|---:|---:|---|
| 0.09 | 0.30 | 0.36 | 0.23810 | 0.29 exceeds only the two-time ceiling |
| 0.45 | 0.43 | 0.36 | 0.58974 | 0.42 exceeds only the one-time ceiling |

Reject the joint preparation, dynamics and calibration model for strict excess over an applicable ceiling. Use the most permissive ceilings over independently calibrated threshold, width and timing intervals. Keep all failures in the denominators and include misclassification and loss in the bias budgets. For both examples and up to three rates each, the simultaneous sampling failure bound is $12e^{-12.8}<0.000034$. The two inequalities computed on the same data require no additional sampling draws. Include calibration uncertainty separately. If only the late reading is used, the first example remains open.

## Failures and checks

[Controls](ceiling-tests.csv) preserve a remote spectator at energy 10 without changing the width occupied by the wave. A resonant pair of width 1 can transfer completely to its partner. A wrong pointer projecting onto a combination of that partner and the spectator with squared weights 0.9 and 0.1 reports 90% at mean offset 1. The correct high-band probability at threshold 0.8 is zero. This pointer does not measure the specified spectral projection. In a separate control a true occupied width of 2 with threshold 0.8 permits 84%, which would falsely reject an assumed width of 1.

[Program](ceiling.py) compares the projected states, direct exponential, trace norm and a [two-mode scan](ceiling-data.csv) at 151 thresholds. [Random checks](ceiling-random.csv) include 1,600 signed or nonnegative receiver designs up to dimension 24, seed 620811, tolerance $10^{-9}$. The [crossover data](ceiling-compare.csv) are calculated predictions. No experimental records were used.

**Decision.** This is a use of the standard trace distance. It removes an early measurement and a sign restriction when the single-time ceiling suffices. It supplies no mechanism to make an arrival last. The next question is what can persist after an autonomous contact is left alone.
