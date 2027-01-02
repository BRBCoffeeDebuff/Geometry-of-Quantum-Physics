# 86F · A receiver that adds two powers

[Index](README.md) · [Prior work and test design](widearrival-protocol.md) · [Program](widearrival.py) · [Data](widearrival-data.csv) · [Grid refinement](widearrival-trials.csv) · [Rational check](widearrival-checks.csv) · [Replay](README.md#replay)

A detector that adds two output powers can beat the single-output ceiling in [86E](realarrival.md). It can collect about **41.01%** where a single real output tops out near 39.02%. Even an unlimited number of real outputs cannot get to 41.013% in this test. With a loop phase a single output reaches 62.21%.

A receiver can exploit the fact that a sine component and a cosine component need not arrive at the same output. A single total strength calibration still limits both. The last condition matters. Four connections each of strength 0.35 can deliver **79.39%** into four counted modes. Together their strength is 0.70.

![Real output sums approach a rigorous ceiling that remains below a complex loop example](widearrival.png)

## An upper certificate for any number of modes

Use real unit input $u$, real symmetric static $H$ with launch spectrum in $[-1,1]$ after scaling and carrier removal, and a real orthogonal projector $P$ with $Pu=0$ and $\|PHu\|\le d$. As before, $t$ is the angular half bandwidth times elapsed time. Set $C=\cos(tH)$, $S=\sin(tH)$. For any real $a,b$ and $g>1$,

$$
q=\|P e^{-itH}u\|^2
\le \frac{g b^2d^2}{g-1}
+\max_{0\le x\le1}
\left[(\cos(tx)-a)^2+g(\sin(tx)-bx)^2\right].
$$

Indeed the two projected real vectors contribute separately, $q=\|PCu\|^2+\|PSu\|^2$. Subtract $au$ from the first and split the second into $P(S-bH)u+bPHu$. Use $\|v+w\|^2\le g\|v\|^2+g\|w\|^2/(g-1)$ by completing the square. Drop the projections on the two residuals, then take a spectral average and use evenness. The certificate does not depend on target rank.

**Numerical value with a rigorous enclosure.** For $t=\pi/2$, $d=0.35$ use the exact decimals $a=0.50046$, $b=0.96115$, $g=3.775$. The bracketed expression has absolute second derivative below 101 since it is bounded in curvature by

$$
2t^2(2+|a|)+2g\big[(t+|b|)^2+(1+|b|)t^2\big].
$$

On 1,024 equal intervals the error of linear interpolation is at most $101/(8\cdot1024^2)$. The program's cert function encloses $\pi/2$ by alternating series in Machin's identity, evaluates sine and cosine at the upper clock bound by rational Taylor polynomials and adds $2\cdot10^{-9}$ to each absolute residual for series and clock errors. The resulting exact rational bound is below **0.410127**. Smoothing, random trials and optimizer convergence play no role in that conclusion.

## A lower certificate with just four modes

Use two real pairs, each having one even and one odd direction. In each pair the real Hamiltonian connects the two directions with rate $y$ or 1, respectively. Launch only in the even plane with components $u=(\sqrt w,\sqrt{1-w})$. Count its orthogonal even direction and one odd direction $p$. Write

$$
X=(\sqrt w\,y,\sqrt{1-w}),\quad n=X^TX,\quad
p=\frac{dX+\sqrt{n-d^2}(X_2,-X_1)}{n}.
$$

For $y=0.285,w=0.556$, $n>d^2$, the direction is unit length and $p^TX=d$. At $\pi/2$ the total probability is

$$
w(1-w)\cos^2(ty)+
\left[
\frac{d(w y\sin(ty)+1-w)+
\sqrt{(n-d^2)w(1-w)}(\sin(ty)-y)}{n}
\right]^2.
$$

This follows by evolving each pair as a two-mode rotation and projecting the even and odd parts. The same rational procedure and a lower square root from integer arithmetic give **more than 0.410109**. The certified gap is less than 0.000018. A small change of the two parameters improves the numerical lower bound further. No proof that these four modes are always optimal is needed for the test.

In the other rows an independent optimization of the certificate is checked on progressively finer grids with curvature allowance. A separate two-parameter search evolves real matrices, verified by matrix exponential and DOP853 to $10^{-8}$. The held-out case is $t=1.314,d=0.287$. Only the named primary enclosure uses rational arithmetic. The four-link counterexample has a single bright target combination with coupling $\sqrt4\cdot0.35$, so its measured fraction is $\sin^2(0.70\pi/2)$.

## Instrument interpretation

First measure the sum of the **squared** initial field slopes into all counted modes on independent calibration pulses. Take its square root in half-bandwidth units. Verify that the receiver adds powers, that the initial signal has no component there, and that the clock is no later than the benchmark. A common rescaling of the generator covers earlier times. In an analogue experiment compare the lower confidence limit on total fraction to 0.410127 after calibration. For a prospective single-excitation test, with total upward probability bias at most 0.02, reject the specified real apparatus at 480 or more definite successes in 1,000 independent launches. Hoeffding gives less than 0.007 conditional error. Keep misses in the denominator and use just this one aggregate test. The individual-output test would be a separate hypothesis if run too.

A high early fraction challenges a specific symmetry and calibration model. Complex wave optics and ordinary quantum mechanics agree here. The fraction still scales to a continuously variable action in a classical apparatus.
