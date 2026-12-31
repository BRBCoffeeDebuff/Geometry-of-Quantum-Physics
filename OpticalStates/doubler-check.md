# 42V · Phase cancellation and a spectral null test

[Explanation](doubler.md) · [Proof](doubler-proof.md) · [Protocol](doubler-protocol.md) · [Code](doubler.py) · [Plot](doubler_plot.py)

## The apparent numerical failure

Let $d=2^k$ and $\theta_d=-2\arctan(\omega/d)$. The following two integer combinations avoid assuming that we can directly implement the lower-order rotations in the proof.

* $2\theta_{2d}-\theta_d$ starts at $-\omega^3/(2d^3)$. Multiply by $-2d^3$.
* $\theta_d-10\theta_{2d}+16\theta_{4d}$ starts at $-9\omega^5/(32d^5)$. Multiply by the nearest integer to $-32d^5/9$.

For either expression on $|\omega|\le1$ and $d\ge2$ the terms from the leading term onward alternate in sign for fixed positive $\omega$ and decrease in magnitude. For the cubic the extra series factor in magnitude is $1-2^{1-n}$ at odd order $n\ge3$, for the quintic it is $(1-2^{1-n})(1-2^{3-n})$ at $n\ge5$. Each lies between .70 and 1, while the next power brings a factor at most $1/4$. Thus rounding error in the leading coefficient plus magnitude of the first omitted term bounds the uniform phase error. Negative frequencies follow by oddness.

[Data](doubler-data.csv) combine these bounds, 75-digit direct evaluation at the endpoint, a series after exact cancellation and naive float64 subtraction on 2,001 points. Both bounds pass .001 at held-out $k=8,10$. At $k=10$ the analytic quintic bound is below $8.95\times10^{-7}$ radian while the maximum direct float64 error is .00699. The two large leading terms have canceled before a multiplier of about $4\times10^{15}$ is applied. The cubic and quintic examples at that scale require respectively $6.44\times10^9$ and $1.08\times10^{17}$ elementary statistical factors counting absolute powers. These are symmetry arguments using inverses, with no claim of a stable physical implementation. Small experimental errors in a filter identity can grow drastically under repetition.

## How an octave comparison can fail

Choose real tests with $A=1$ and normalized cost uniform over $\log(\omega/\omega_*)$ within half-width $d$ of $\log c$. For example $|\widehat h|=\sqrt{\pi/(2d)}/\omega$ there on positive frequencies, with conjugate reflection. Use the mean cosine of the weighted real field, no detection threshold. For the 30% ripple in [§3](doubler-proof.md) the variance is
$$
 1+.3\cos(q\log c)\frac{\sin(qd)}{qd},\qquad q=2\pi/\log 2.
$$
The score is the exponential of minus half the variance. Independent [direct integration](doubler-windows.csv) over ordinary frequency agrees within $10^{-7}$. Both the flat and modulated cases can be simulated by linearly filtering a Gaussian source. These are auxiliary statistics. No physical quantum channel is presumed at this normalization.

At the sole [declared comparison](doubler-contrast.csv), $d=.05$, subtract the score at 1 from that at $\sqrt2$. Flat weight gives zero. The ripple gives $.70111519-.52470613=.17640906$. At 2 the result is exactly the same as at 1. A full octave of averaging also hides the ripple. Use **6,024 independent launches per setting**. Above .08820453 reject equal scores, below it reject this specific ripple with directional error .01 and bias at most .005 on each score. This uses paired differences in $[-2,2]$ and the same Hoeffding calculation as [42U](onefilter-check.md). The other widths and frequencies are diagnostic. A phase-shifted ripple or a different periodic function can evade this test.

Record every trigger. Check the actual receiver functions by independently calibrated tone sweeps, relative gain, noise floors and the finite-time approximation to a sharp band. As one sufficient budget, an $A$-norm error $\sqrt{A(\delta h)}\le .003$ costs at most $\sqrt{1.3}\times.003$ in either mean by the cosine bound. That leaves about .0015 for all other errors, including corruption at twice the affected fraction. Any probability of failed calibration must be included separately. This is a proposal for a signal analogue. Reflection positivity and physical field readings are separate checks.

Reproduce with `python3 -B OpticalStates/doubler.py` and `python3 -B OpticalStates/doubler_plot.py` from the root. See [Replay](README.md#replay). No random draws.
