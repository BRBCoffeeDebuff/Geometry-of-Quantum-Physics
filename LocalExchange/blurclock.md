# 72B · Two spectra through one clock

[Index](README.md) · [Prior work and test design](blurclock-protocol.md) · [Program](blurclock.py) · [Data](blurclock-data.csv) · [Shift scan](blurclock-scan.csv) · [Trials](blurclock-trials.csv) · [Risk](blurclock-risk.csv) · [Replay](README.md#replay)

**Compare the same pulse through two instruments with the same resolution.** One reads the frequencies that generate its time evolution. The other weighs the pulse and divides by a proposed action. Give both spectra the blur of the same finite clock. A low rate of failures in the [phase return test](delaycheck.md) guarantees that these two blurred histograms nearly coincide. No list of colors or minimum separation is needed.

Two perfectly sharp lines illustrate why the blur matters. Shift one line by any nonzero amount. In principle all its weight lies somewhere the other has none. A short experiment cannot see an arbitrarily small displacement. In the example a shift of .02 gives a failure rate of .00181, placing an upper bound of .085 on the difference of probabilities of **any** event after the common blur. The largest difference on the numerical grid is about .021.

![Shared clock resolution turns sharp lines into overlapping shapes. The unblurred distributions can be completely distinct.](blurclock.png)

The left panel uses a larger shift of .20 for visibility. The orange curve at right is evaluated at the exact failure rate. When only an upper confidence limit is available, the rule below is needed.

## A geometric bound

Let $\mu$ be the spectral law of the time generator $K$ on the actual state $\rho$, and $\nu$ the law of the meter reading $y/J_0$ on that state. Keep the stable instrument and controlled phase assumptions in [71Z](delaycheck.md). The quantities $K$ and $B=\widehat Y/J_0$ may have continuous spectra and need no moment bounds. Draw a delay with density $|w(t)|^2$ supported on $[0,T]$ with integral one. Use the Fourier convention

$$
\widehat w(x)=\frac1{\sqrt{2\pi}}\int e^{ixt}w(t)\,dt,\qquad r(x)=|\widehat w(x)|^2 .
$$

With mean failure $p$ the claim is

$$
\operatorname{TV}(\mu*r,\nu*r)\ \le\ 2\sqrt{p(1-p)}.
$$

TV is the supremum of the absolute probability difference over events. The convolution adds the same specified noise law independently to each reading. The same estimate holds for half the trace norm of the difference of the smoothed classical outputs together with any untouched reference entangled with this preparation.

**Proof.** Purify $\rho$ by a unit vector $\psi$, acting trivially on its companion. In the Hilbert space of square-integrable vector functions of time form the two unit vectors

$$
f(t)=w(t)W e^{-itK}\psi,\qquad h(t)=w(t)e^{-itB}W\psi
$$

with $W$ the isometry of the meter. Their squared distance is $4p$ by the actual single-delay flag experiment. Consequently $\operatorname{Re}\langle f,h\rangle=1-2p$. The trace distance of their pure states is $\sqrt{1-|\langle f,h\rangle|^2}$, by diagonalizing in their span. This is at most $2\sqrt{p(1-p)}$.

Fourier transformation in the time coordinate preserves both norms and inner product. The transformed vectors are $W\widehat w(x-K)\psi$ and $\widehat w(x-B)W\psi$ by the spectral theorem. The meter cannot change the norm of the first vector because $W$ is isometric. Their squared norms therefore give the two displayed convolutions. Reading the frequency variable and discarding the meter cannot increase trace distance, even when retaining the companion. This proves the claim. The time register exists in the proof. Only one randomly chosen delay and one flag are needed physically.

For an upper confidence limit $p_+$ use $2\sqrt{q(1-q)}$ with $q=\min(p_+,1/2)$. The bound can decrease past one half only when a **lower** bound on a large failure rate is also known. Agreement of the histograms alone is weaker. For example, swapping two energy labels preserves the histogram of an equal mixture while allowing every individual assignment to be wrong.

## What can be said before smoothing?

Write $\tau(d)=\int_{|x|>d}r(x)\,dx$ and $S^d$ for the closed $d$-neighborhood of a Borel set $S$. Adding noise moves a reading by at most $d$ except on probability $\tau(d)$. Apply that observation before and after the TV bound to obtain

$$
\mu(S)\le\nu(S^{2d})+2\tau(d)+2\sqrt{p(1-p)}
$$

and the reverse inequality with the laws interchanged. This is an additive resolution guarantee. It permits a rare interval to disappear entirely. It need not imply multiplicative confidence.

For $w(t)=\sqrt{2/T}\sin(\pi t/T)$ inside the window, zero elsewhere,

$$
r(x)=\frac{4\pi T\cos^2(xT/2)}{(\pi^2-x^2T^2)^2},\qquad
\int x^2r(x)\,dx=\int |w'(t)|^2dt=\frac{\pi^2}{T^2}.
$$

The formula uses continuous limits at $xT=\pm\pi$. The derivative identity is Plancherel with zero endpoints. This window minimizes the second moment among normalized finite-variance windows by the Dirichlet inequality. The [prior literature](blurclock-protocol.md) distinguishes the optimum for a prescribed tail. At $d=8\pi/T$ the second moment alone bounds the tail by $1/64$. Direct integration gives .000274. A positive energy can have a negative smoothed coordinate. Clipping both at zero is further common processing and preserves the TV guarantee.

## Checks, failure and decision

* The close pair that defeated [72A](rawdelay.md) at the wrong assumed gap gives $p\approx2.26\times10^{-10}$ here. The two smoothed probability laws on the coherent input are within .000031. The 50% error on **separate** input levels remains. The two questions have different answers.
* A meter offset of .08 throughout a uniform band from 1 to 2 gives $p=.02855$. Direct continuous draws gave .02922 in 64,000 launches. With an arbitrarily small shift of a single line, unsmoothed TV remains one while the failure tends to zero. This rules out replacing the convolution by an exact histogram.
* The code compares a characteristic function with flag propagation, checks the removable singularities by integrating the window, and refines frequency grids from .02 to .005. The largest observed change in TV was .000012. The finite integration range omits at most .000386 by the second moment for either law. Grid changes are diagnostic. The theorem is analytic. The continuous band gave matching results at 32 and 64 Gaussian nodes. Both sample sizes passed with seed 72002.

To certify smoothed TV below .10 require zero failures in 3,600 independent attempts. A bad law needs $p\ge(1-\sqrt{.99})/2$. Even with an adverse .0002 bias the chance of a false pass is below .000246. At the other bias extreme a perfect device could fail to certify about 51% of the time. This design is conservative and poorly tolerant of false flags. Keep all attempts. Use independently calibrated waits, energy and control phase, check missing and late readout, and verify that the meter channel does not adapt to the delay. Out-of-range records count against certification. The calibration budget is hypothetical.

**Simplicity.** The argument replaces frequency identification by the distance of two unit vectors. It accommodates coherences and continuous spectra at once. Ordinary quantum mechanics supplies the identical calculation, including the probability rule, purification and the controlled time evolution. No new spacetime coordinate or energy scale follows.
